# Attention & AlphaZero Experiments

Two things live in this folder:

1. A from-scratch single-head attention implementation (`attention.py`, `attention.js`).
2. An AlphaZero-style self-play loop for tic-tac-toe built on that attention block (`train_alphazero.ipynb`).

---

# Part 1 — Single-Head Attention

- For my scope, I do not think I will be implementing multi-head attention for now.

## Core Concept
Attention allows each word to "look at" other words and decide how much to focus on them.

## Example: "the cat sat"

### Step 1: Create Q, K, V vectors
For each word, we have three vectors:
- **Query (Q)**: "What am I looking for?"
- **Key (K)**: "What do I contain?"
- **Value (V)**: "What do I offer?"

### Step 2: Calculate attention scores
For the word "sat", compute how much it should attend to each word:
```
score_the = Q_sat · K_the
score_cat = Q_sat · K_cat
score_sat = Q_sat · K_sat
```

### Step 3: Scale the scores
```
scaled_scores = scores / sqrt(d_k)
```
Where d_k is the dimension of the key vectors i.e vector embedding dimension. This prevents very large values.

### Step 4: Apply softmax
Convert scores to weights that sum to 1:
```
weights = softmax(scaled_scores)
// Example result: [0.1, 0.6, 0.3]
```

### Step 5: Weighted sum of values
The new representation of "sat" is:
```
output_sat = 0.1 * V_the + 0.6 * V_cat + 0.3 * V_sat
```

## Key Insight
"sat" now contains information from "cat" (weight 0.6), making it aware that a cat is doing the sitting.

## The Formula
Attention(Q, K, V) = softmax(Q · K^T / sqrt(d_k)) · V

---

# Part 2 — AlphaZero Self-Play (tic-tac-toe)

## Current implementation

`train_alphazero.ipynb` is the main file. The self-play loop in it is the main implementation.

- **Network** — `AlphaZeroTicTacToeTransformer`, ~2k params: board of 9 ints → embedding + positional encoding → single-head self-attention with residual → FFN with residual → policy head (one logit per cell) + value head (tanh). The value head flattens all 9×16 rather than mean-pooling so empty cells don't dilute piece signal.
- **Search** — `PUCTNode` in `data_generation_script/puct_mcts.py`, with `c_puct = 2.0`, root Dirichlet noise ε = 0.25 and α = `10 / n_legal` during self-play, and the policy target taken from visit counts.
- **Self-play loop** — 100 games and 100 sims/move per iteration, temperature 2 for the first 2 plies, replay buffer capped at 3000 positions, 30 training steps at batch 128, loss `MSE(v, z) − mean(Σ π · log p)`, promotion at ≥ 0.55 over 100 games with sides swapped.
- **Diagnostics** — `buffer_floors()` gives the policy and value floors that loss numbers must be compared against (mean π entropy ≈ 1.22 nats, mean z² ≈ 0.50).

## Future plan

1. **Batch PUCT leaf evaluation.** Search currently forwards one board at a time. Collect leaves across a simulation step into one forward pass with virtual loss, or batch across parallel self-play games. This is the main speedup.
2. **Tree reuse.** Reuse the selected subtree as the new root instead of rebuilding `PUCTNode` every move.
3. **Scale to a larger game.** Same loop, different state and action space:
   - Ultimate Tic-Tac-Toe
   - Connect Four
   - Chess
   - Go
   - Sokoban
4. **Read the MiniGo paper properly.** I have not dug into its implementation yet. The plan is to study it and then pull whatever applies into this loop to improve it.

## References

- [Attention is all you need](https://arxiv.org/pdf/1706.03762)
- [Mastering the Game of Go without Human Knowledge (AlphaGo Zero)](https://discovery.ucl.ac.uk/id/eprint/10045895/1/agz_unformatted_nature.pdf)
- [Accelerating Self-Play Learning in Go (MiniGo)](https://arxiv.org/pdf/1902.10565)
- [What rebuilding AlphaGo teaches us about self-play, RL, and future of LLMs — Eric Jang](https://www.youtube.com/watch?v=X_ZVSPcZhtw)
