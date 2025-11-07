import numpy as np

def needleman_wunsch(seq1, seq2, match=1, mismatch=-1, gap=-1):
    m, n = len(seq1) + 1, len(seq2) + 1
    
    score_matrix = np.zeros((m, n), dtype=int)
    
    traceback = np.zeros((m, n), dtype=str)
    traceback[:, :] = 'X'
    
    for i in range(1, m):
        score_matrix[i][0] = gap * i
        traceback[i][0] = '↑'
    
    for j in range(1, n):
        score_matrix[0][j] = gap * j
        traceback[0][j] = '←'
    
    traceback[0][0] = 'O'
    
    for i in range(1, m):
        for j in range(1, n):
            if seq1[i-1] == seq2[j-1]:
                diagonal_score = score_matrix[i-1][j-1] + match
            else:
                diagonal_score = score_matrix[i-1][j-1] + mismatch
            
            up_score = score_matrix[i-1][j] + gap
            left_score = score_matrix[i][j-1] + gap
            
            max_score = max(diagonal_score, up_score, left_score)
            score_matrix[i][j] = max_score
            
            if max_score == diagonal_score:
                traceback[i][j] = '↖'
            elif max_score == up_score:
                traceback[i][j] = '↑'
            else:
                traceback[i][j] = '←'
    
    aligned_seq1 = []
    aligned_seq2 = []
    
    i, j = m - 1, n - 1
    
    while i > 0 or j > 0:
        current = traceback[i][j]
        
        if current == '↖':
            aligned_seq1.append(seq1[i-1])
            aligned_seq2.append(seq2[j-1])
            i -= 1
            j -= 1
        elif current == '↑':
            aligned_seq1.append(seq1[i-1])
            aligned_seq2.append('-')
            i -= 1
        elif current == '←':
            aligned_seq1.append('-')
            aligned_seq2.append(seq2[j-1])
            j -= 1
        else:
            break
    
    aligned_seq1.reverse()
    aligned_seq2.reverse()
    
    return score_matrix, traceback, aligned_seq1, aligned_seq2


def print_alignment_matrix(seq1, seq2, matrix, title="Alignment Matrix"):
    print(f"\n{title}")
    print("=" * 50)
    
    print("      ", end="")
    print("    -", end="")
    for char in seq2:
        print(f"    {char}", end="")
    print()
    
    for i in range(len(seq1) + 1):
        if i == 0:
            print("  -", end="")
        else:
            print(f"  {seq1[i-1]}", end="")
        
        for j in range(len(seq2) + 1):
            print(f"  {matrix[i][j]:3d}", end="")
        print()


def print_traceback_matrix(seq1, seq2, traceback, title="Traceback Matrix"):
    print(f"\n{title}")
    print("=" * 50)
    
    print("      ", end="")
    print("  -", end="")
    for char in seq2:
        print(f"  {char}", end="")
    print()
    
    for i in range(len(seq1) + 1):
        if i == 0:
            print("  -", end="")
        else:
            print(f"  {seq1[i-1]}", end="")
        
        for j in range(len(seq2) + 1):
            print(f"  {traceback[i][j]}", end="")
        print()


def solve_problem_5():
    print("=" * 60)
    print("Problem 5: Needleman-Wunsch String Alignment")
    print("=" * 60)
    
    seq1 = "ATAGACCC"
    seq2 = "CACGAGTA"
    
    print(f"\nSequence 1: {seq1}")
    print(f"Sequence 2: {seq2}")
    
    print("\n" + "=" * 60)
    print("Part 1: Match=+1, Mismatch=-1, Gap=-1")
    print("=" * 60)
    
    score_matrix, traceback, aligned1, aligned2 = needleman_wunsch(
        seq1, seq2, match=1, mismatch=-1, gap=-1
    )
    
    print_alignment_matrix(seq1, seq2, score_matrix)
    print_traceback_matrix(seq1, seq2, traceback)
    
    print("\nOptimal Alignment:")
    print(f"Sequence 1: {''.join(aligned1)}")
    print(f"            {''.join(['|' if a1 == a2 else ' ' for a1, a2 in zip(aligned1, aligned2)])}")
    print(f"Sequence 2: {''.join(aligned2)}")
    print(f"\nAlignment Score: {score_matrix[-1][-1]}")
    
    print("\n" + "=" * 60)
    print("Part 2: Match=+1, Mismatch=-1, Gap=-2")
    print("=" * 60)
    
    score_matrix2, traceback2, aligned1_2, aligned2_2 = needleman_wunsch(
        seq1, seq2, match=1, mismatch=-1, gap=-2
    )
    
    print_alignment_matrix(seq1, seq2, score_matrix2, 
                          "Alignment Matrix (Gap=-2)")
    
    print("\nOptimal Alignment with Gap=-2:")
    print(f"Sequence 1: {''.join(aligned1_2)}")
    print(f"            {''.join(['|' if a1 == a2 else ' ' for a1, a2 in zip(aligned1_2, aligned2_2)])}")
    print(f"Sequence 2: {''.join(aligned2_2)}")
    print(f"\nAlignment Score: {score_matrix2[-1][-1]}")
    
    print("\n" + "=" * 60)
    print("Comparison of Alignments")
    print("=" * 60)
    
    if aligned1 == aligned1_2 and aligned2 == aligned2_2:
        print("The optimal alignment DID NOT change with different gap penalty.")
    else:
        print("The optimal alignment DID change with different gap penalty.")
        print("\nAlignment with gap=-1:")
        print(f"  {''.join(aligned1)}")
        print(f"  {''.join(aligned2)}")
        print("\nAlignment with gap=-2:")
        print(f"  {''.join(aligned1_2)}")
        print(f"  {''.join(aligned2_2)}")
    
    print("\n" + "=" * 60)
    print("Analysis")
    print("=" * 60)
    print("When the gap penalty increases from -1 to -2:")
    print("- Gaps become more expensive")
    print("- The algorithm prefers mismatches over gaps when possible")
    print("- This can lead to different optimal alignments")
    
    gaps1 = aligned1.count('-') + aligned2.count('-')
    gaps2 = aligned1_2.count('-') + aligned2_2.count('-')
    
    mismatches1 = sum(1 for a1, a2 in zip(aligned1, aligned2) 
                     if a1 != '-' and a2 != '-' and a1 != a2)
    mismatches2 = sum(1 for a1, a2 in zip(aligned1_2, aligned2_2) 
                     if a1 != '-' and a2 != '-' and a1 != a2)
    
    print(f"\nGap=-1 alignment: {gaps1} gaps, {mismatches1} mismatches")
    print(f"Gap=-2 alignment: {gaps2} gaps, {mismatches2} mismatches")


if __name__ == "__main__":
    solve_problem_5()
