
# Function definitions
def game_process(player, n):

    player.append(n)
    grid.remove(n)


def input_cell_valid(player_str, grid):

    print('Cells available ' + str(grid))
    n = input(player_str +' input cell number: ')

    #Catch input errors
    try:
        n = int(n)
    except:
        print ('Type an integer 1-9')
        return False

    if n not in grid:
        print ('This cell is not available')
        return False

    return int(n)

def print_grid(p1, p2):
   graph = ["."]*9

   for p in p1:
    graph[p-1] = 'X'

   for p in p2:
    graph[p-1] = 'O'

   print( "  ")
   print(*graph[0:3])
   print(*graph[3:6])
   print(*graph[6:9])
   print( "  ")


def check_if_winning(p, winning_solutions):
  found_solution = False

  if len(p)>2:
      for solution in winning_solutions:
        intersection = set(p).intersection(solution)
        if len(intersection) == 3:
          found_solution = True

  return found_solution


#Initialize
winning_solutions= [(1,2,3), (4,5,6), (7,8,9), (1,4,7), (2,5,8), (3,6,9), (1,5,9), (3,5,7)]

grid = list(range(1,10))

player_str_1 = input("Player 1 name ")
player_str_2 = input("Player 2 name ")

cell_list_1 = []
cell_list_2 = []

# Overall game loop
keep_playing = True

while keep_playing:

  for player_str, cell_list in list(zip([player_str_1,player_str_2], [cell_list_1,cell_list_2])):

    #Loop to get a valid number
    n = False
    while n is False:
        n = input_cell_valid(player_str, grid)

    game_process(cell_list, n)
    print_grid(cell_list_1, cell_list_2)

    has_won = check_if_winning(cell_list, winning_solutions)
    if has_won:
      print(player_str +" wins")
      keep_playing = False
      break

    if len(grid) == 0:
      print("Draw!")
      keep_playing = False
      break
