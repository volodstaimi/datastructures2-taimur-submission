import random
import numpy as np

class KnightsTour:
    def __init__(self, board_size=8):
        self.board_size = board_size
        self.board = None
        self.moves = [
            (2, 1), (1, 2), (-1, 2), (-2, 1),
            (-2, -1), (-1, -2), (1, -2), (2, -1)
        ]
        
    def is_valid_move(self, x, y):
        return (0 <= x < self.board_size and 
                0 <= y < self.board_size and 
                self.board[x][y] == 0)
    
    def is_closed_tour(self, start_x, start_y, curr_x, curr_y):
        for dx, dy in self.moves:
            if curr_x + dx == start_x and curr_y + dy == start_y:
                return True
        return False
    
    def KnightsTourBacktracking(self, startingPosition: tuple[int, int]) -> tuple[bool, list[list[int]]]:
        start_x, start_y = startingPosition
        self.board = np.zeros((self.board_size, self.board_size), dtype=int)
        
        def count_onward_moves(x, y):
            count = 0
            for dx, dy in self.moves:
                if self.is_valid_move(x + dx, y + dy):
                    count += 1
            return count
        
        def backtrack(x, y, move_count):
            self.board[x][y] = move_count
            
            if move_count == self.board_size * self.board_size:
                if self.is_closed_tour(start_x, start_y, x, y):
                    return True
                else:
                    self.board[x][y] = 0
                    return False
            
            next_moves = []
            for dx, dy in self.moves:
                next_x, next_y = x + dx, y + dy
                if self.is_valid_move(next_x, next_y):
                    priority = count_onward_moves(next_x, next_y)
                    next_moves.append((priority, next_x, next_y))
            
            next_moves.sort()
            
            for _, next_x, next_y in next_moves:
                if backtrack(next_x, next_y, move_count + 1):
                    return True
            
            self.board[x][y] = 0
            return False
        
        success = backtrack(start_x, start_y, 1)
        return (success, self.board.tolist())
    
    def KnightsTourLasVegas(self, startingPosition: tuple[int, int]) -> tuple[bool, list[list[int]]]:
        start_x, start_y = startingPosition
        self.board = np.zeros((self.board_size, self.board_size), dtype=int)
        
        x, y = start_x, start_y
        move_count = 1
        self.board[x][y] = move_count
        
        while move_count < self.board_size * self.board_size:
            valid_moves = []
            for dx, dy in self.moves:
                next_x, next_y = x + dx, y + dy
                if self.is_valid_move(next_x, next_y):
                    valid_moves.append((next_x, next_y))
            
            if not valid_moves:
                return (False, self.board.tolist())
            
            next_x, next_y = random.choice(valid_moves)
            
            move_count += 1
            self.board[next_x][y] = move_count
            x, y = next_x, next_y
        
        success = self.is_closed_tour(start_x, start_y, x, y)
        return (success, self.board.tolist())
    
    def visualize_board(self, board=None):
        import matplotlib.pyplot as plt
        
        if board is None:
            board = self.board
        
        fig, ax = plt.subplots(figsize=(8, 8))
        
        for i in range(self.board_size):
            for j in range(self.board_size):
                color = 'lightgray' if (i + j) % 2 == 0 else 'white'
                ax.add_patch(plt.Rectangle((j, self.board_size - 1 - i), 1, 1, 
                                          facecolor=color, edgecolor='black'))
                
                if board[i][j] > 0:
                    ax.text(j + 0.5, self.board_size - 1 - i + 0.5, 
                           str(int(board[i][j])),
                           ha='center', va='center', fontsize=10, fontweight='bold')
        
        ax.set_xlim(0, self.board_size)
        ax.set_ylim(0, self.board_size)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('Knight\'s Tour', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.show()
        return fig

def main():
    kt = KnightsTour()
    
    while True:
        print("\n=== Knight's Tour (Closed Version) ===")
        print("1. Backtracking Algorithm")
        print("2. Las Vegas Algorithm")
        print("3. Compare Success Rates (10000 runs)")
        print("4. Exit")
        
        try:
            choice = input("\nSelect option (1-4): ").strip()
            
            if choice == '4':
                print("Exiting...")
                break
            
            if choice in ['1', '2']:
                print(f"Enter starting position (0-7 for both x and y)")
                x = int(input("X coordinate: "))
                y = int(input("Y coordinate: "))
                
                if not (0 <= x < 8 and 0 <= y < 8):
                    print("Invalid position! Must be between 0 and 7")
                    continue
                
                if choice == '1':
                    success, board = kt.KnightsTourBacktracking((x, y))
                    algorithm = "Backtracking"
                else:
                    success, board = kt.KnightsTourLasVegas((x, y))
                    algorithm = "Las Vegas"
                
                print(f"\n{algorithm} Algorithm Result:")
                print(f"Success: {success}")
                print("\nBoard state:")
                board_array = np.array(board)
                print(board_array)
                
                kt.board = board_array
                kt.visualize_board()
                
            elif choice == '3':
                print("\nCalculating success rates (10000 runs each)...")
                print("Using starting position (0, 0)")
                
                backtrack_success = 0
                for _ in range(10000):
                    success, _ = kt.KnightsTourBacktracking((0, 0))
                    if success:
                        backtrack_success += 1
                
                lasvegas_success = 0
                for _ in range(10000):
                    success, _ = kt.KnightsTourLasVegas((0, 0))
                    if success:
                        lasvegas_success += 1
                
                print(f"\nResults after 10000 runs:")
                print(f"Backtracking success rate: {backtrack_success/100:.2f}%")
                print(f"Las Vegas success rate: {lasvegas_success/100:.2f}%")
                
            else:
                print("Invalid option! Please select 1-4")
                
        except ValueError:
            print("Invalid input! Please enter a number.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
