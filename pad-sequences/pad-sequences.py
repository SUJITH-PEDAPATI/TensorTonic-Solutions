import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if (len(seqs) == 0): return np.empty((0,0),dtype = int)
    maxLen = 0
    for sequences in seqs: maxLen = max(maxLen,len(sequences))
    padded_sequences = []
    for sequence in seqs:
        seq_copy = list(sequence)
        if ((max_len is None)):
            if ((len(sequence) < maxLen)):
                for i in range(0,(maxLen - len(sequence))): seq_copy.append(pad_value)
        else:
            if ( len(sequence) < max_len): 
                for i in range(0,(max_len - len(sequence))): seq_copy.append(pad_value)
            elif ( len(sequence) > max_len):
                for i in range(len(sequence) - max_len): seq_copy.pop()
        padded_sequences.append(seq_copy)
    return np.array(padded_sequences,dtype = int)