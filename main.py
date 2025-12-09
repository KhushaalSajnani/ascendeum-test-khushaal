import random


def dice_roll(): # Function returns random value from 1 to 6
    return int(random.randint(1,6))

def game():
    board = generate_board()
    players: list[str] = []
    score_board: dict[str, int] = {}
    player_coordinates: dict[str, tuple] = {}

    for i in range(1, 5):
        player_name = input('Enter {} player name: '.format(i))
        players.append(player_name)
        score_board[player_name] = 0
        player_coordinates[player_name] = (0, )

    print('Starting the game for players: ', players)

    flag = 1
    while flag:
        for player in players:
            print("Player {}'/s turn".format(player))
            input('Hit enter to roll the dice!')

            # getting dice output
            dice_output = dice_roll()
            print('Player {} has got {}'.format(player, str(dice_output)))

            # getting current score of the player
            current_player_score = score_board[player]

            if dice_output + current_player_score == 16:
                print('Congratulations {}, you have won the game!!'.format(player))
                score_board[player] = score_board[player] + dice_output
                player_coordinates[player] = find_coordinates(board, score_board[player])
                print(score_board)
                flag = 0
                break

            elif dice_output + current_player_score > 16:
                print('Cannot move the player as total crosses 16')
                continue
            else:
                if score_board[player] + dice_output in score_board.values():
                    print("There's a cut")
                    for key,value in score_board.items():
                        if value == score_board[player] + dice_output:
                            score_board[key] = 0
                else:
                    score_board[player] = score_board[player] + dice_output

                player_coordinates[player] = find_coordinates(board, score_board[player])

        print('Updated score board: ', score_board)
        print('Coordinates: ', player_coordinates)




def generate_board():
    board_size = 4
    board = []
    val = 1

    for i in range(1, board_size + 1):
        row_values = []
        for j in range(1, board_size + 1):
            row_values.append(val)
            val += 1
        if i % 2 == 1:
            board.append(row_values)
        else:
            board.append(row_values[::-1])

    return board


def find_coordinates(board, value):
    if value == 0:
        return 0, 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == value:
                return i + 1, j + 1


if __name__ == '__main__':
    game()

