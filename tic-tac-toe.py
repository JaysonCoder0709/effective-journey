''' we will make the board using dictionary
in which keys will be the location(i.e.: top-left, mid-right, etc.)
and initially it's values will be empty space and then after every 
move we will change the value accodring to the players' choice of move'''

theBoard = {'7': ' ', '8': ' ', '9': ' ' ,
            '4': ' ', '5': ' ', '6': ' ' ,
            '1': ' ', '2': ' ', '3': ' ' ,}

board_keys = []

for key in theBoard:
    board_keys.append(key)

    def printBoard(board):
        print(board['7'] + '|' + board['8'] + '|' + board['9'])
        print('-+-+-')
        print(board['4'] + '|' + board['5'] + '|' + board['6'])
        print('-+-+-')
        print(board['1'] + '|' + board['2'] + '|' + board['3'])
        print('-+-+-')

        turn = 'x'
        count = 0


        for i in range(10):
            printBoard(theBoard)
            print("It's your turn," + turn + ",Move to which place?")

            move = input()

            if theBoard[move] == ' ':
                theBoard[move] = turn
                count += 1
            else:
                print("That place is already filled. Move to which place?")
                continue

            if count >= 5:
                if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['1'] == theBoard['4'] == theBoard['7'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['2'] == theBoard['5'] == theBoard['8'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['3'] == theBoard['6'] == theBoard['9'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break
                elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ':
                    print("Game Over")
                    print(" **** "+ turn + "won. ****")
                    break

            if count == 9:
                print("Game Over")
                print("It's a tie")

            if turn == 'x':
                turn = 'o'
            else:
                turn = 'x'

        restart = input("Do you wanna play again? (Y/N)")
        if restart == 'y' or restart == 'Y':
            for key in board_keys:
                theBoard[key] = " "

            game()

    if __name__ == "__main__":
        game()