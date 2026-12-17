"""
Bi-LSTM with Masked Self-Attention + Global Max Pooling classifier for text classification.

Shared PyTorch architecture definition used both in the Colab training notebook and in
the Streamlit inference app.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

import torch
import torch.nn as nn
from torch.nn.utils.rnn import pack_padded_sequence, pad_packed_sequence

from src.preprocessing import tokenize_for_bilstm

PAD_TOKEN = "<PAD>"
UNK_TOKEN = "<UNK>"
PAD_IDX = 0
UNK_IDX = 1


class SpatialDropout1D(nn.Module):
    """Drops entire embedding channels across the sequence dimension for better NLP regularization."""

    def __init__(self, p: float = 0.25) -> None:
        super().__init__()
        self.dropout = nn.Dropout2d(p)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (batch, seq_len, embed_dim) -> (batch, embed_dim, seq_len, 1)
        x = x.permute(0, 2, 1).unsqueeze(-1)
        x = self.dropout(x)
        return x.squeeze(-1).permute(0, 2, 1)


class BiLSTMAttentionClassifier(nn.Module):
    """
    2-Layer Bidirectional LSTM with Masked Additive Self-Attention + Masked Global Max Pooling.
    Produces rich contextual representations while ignoring <PAD> positions in both recurrence
    (via packed sequences) and pooling.
    """

    def __init__(
        self,
        vocab_size: int,
        embed_dim: int = 128,
        hidden_dim: int = 128,
        num_layers: int = 2,
        num_classes: int = 3,
        embed_dropout: float = 0.25,
        lstm_dropout: float = 0.30,
        fc_dropout: float = 0.40,
        pad_idx: int = PAD_IDX,
    ) -> None:
        super().__init__()
        self.pad_idx = pad_idx
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=pad_idx)
        self.spatial_dropout = SpatialDropout1D(embed_dropout)
        self.lstm = nn.LSTM(
            input_size=embed_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            bidirectional=True,
            dropout=lstm_dropout if num_layers > 1 else 0.0,
        )
        bi_dim = hidden_dim * 2
        self.attention = nn.Sequential(
            nn.Linear(bi_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, 1),
        )
        self.classifier = nn.Sequential(
            nn.LayerNorm(bi_dim * 2),
            nn.Dropout(fc_dropout),
            nn.Linear(bi_dim * 2, hidden_dim),
            nn.GELU(),
            nn.Dropout(fc_dropout * 0.75),
            nn.Linear(hidden_dim, num_classes),
        )

    def forward(self, input_ids: torch.Tensor, lengths: torch.Tensor) -> torch.Tensor:
        batch_size, max_len = input_ids.shape
        safe_lengths = lengths.clamp(min=1, max=max_len)

        embedded = self.spatial_dropout(self.embedding(input_ids))
        packed = pack_padded_sequence(
            embedded,
            safe_lengths.cpu(),
            batch_first=True,
            enforce_sorted=False,
        )
        packed_out, _ = self.lstm(packed)
        lstm_out, _ = pad_packed_sequence(
            packed_out,
            batch_first=True,
            total_length=max_len,
        )

        # Boolean mask: True where token is valid (not PAD)
        mask = input_ids.ne(self.pad_idx)
        # Ensure at least position 0 is unmasked if an input had 0 valid tokens
        empty_rows = ~mask.any(dim=1)
        if empty_rows.any():
            mask = mask.clone()
            mask[empty_rows, 0] = True

        # 1. Masked Additive Attention Pooling
        attn_scores = self.attention(lstm_out).squeeze(-1)  # (B, L)
        attn_scores = attn_scores.masked_fill(~mask, -1e4)
        attn_weights = torch.softmax(attn_scores, dim=1).unsqueeze(-1)  # (B, L, 1)
        attn_pool = torch.sum(lstm_out * attn_weights, dim=1)  # (B, 2*H)

        # 2. Masked Global Max Pooling
        max_masked = lstm_out.masked_fill(~mask.unsqueeze(-1), -1e4)
        max_pool = torch.max(max_masked, dim=1).values  # (B, 2*H)

        combined = torch.cat([attn_pool, max_pool], dim=1)  # (B, 4*H)
        return self.classifier(combined)


def encode_texts_for_bilstm(
    texts: List[str],
    vocab: Dict[str, int],
    max_len: int = 256,
) -> Tuple[torch.Tensor, torch.Tensor]:
    """Convert a batch of cleaned strings into padded token ID tensors and sequence lengths."""
    batch_ids = []
    batch_lengths = []
    for text in texts:
        tokens = tokenize_for_bilstm(text)[:max_len]
        ids = [vocab.get(tok, UNK_IDX) for tok in tokens]
        length = len(ids)
        if length == 0:
            ids = [UNK_IDX]
            length = 1
        if len(ids) < max_len:
            ids.extend([PAD_IDX] * (max_len - len(ids)))
        batch_ids.append(ids)
        batch_lengths.append(length)
    return (
        torch.tensor(batch_ids, dtype=torch.long),
        torch.tensor(batch_lengths, dtype=torch.long),
    )
