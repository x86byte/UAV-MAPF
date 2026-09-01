import re

class TerminalVis:
    @staticmethod
    def DisplayTurns(turns: list[str]) -> None:
        print("\n\033[1;36m=== SIMULATION RESULTS ===\033[0m")
        for i, turn_output in enumerate(turns, start=1):
            if turn_output:
                # Turn in Green
                turn_str = f"\033[1;32mTurn {i:03d}\033[0m"
                
                colored_moves = []
                for move in turn_output.split():
                    if '-' in move:
                        drone, zone = move.split('-', 1)
                        # Drone in Cyan, Zone in Yellow
                        colored_moves.append(f"\033[1;36m{drone}\033[0m-\033[1;33m{zone}\033[0m")
                    else:
                        colored_moves.append(move)
                
                print(f"{turn_str} | {' '.join(colored_moves)}")
            else:
                print(f"\033[1;32mTurn {i:03d}\033[0m | \033[1;30m(No movements)\033[0m")
        print("\033[1;36m==========================\033[0m\n")
