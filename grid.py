#grid class 
#game logic
from random import sample #for shuffle function 

#better outside class.
def create_line_coordinates(cell_size: int) -> list[list[tuple]]: #creates the x, y coordinates for drawing grid lines
    points = []
    for y in range(1, 9):
        #horizontal lines
        temp = []
        temp.append((0, y * cell_size)) #[((0, 100), (0, 200), (0,300...))] horizontal #tuples
        temp.append((900, y * cell_size)) #[((900, 100), (900, 200), (900,300...))] 
        points.append(temp) #append temp likst - cretaes y cooordinates

    for x in range(1, 10): 
        #vertical lines up to 10 to close grid on right side
        temp = []
        temp.append((x * cell_size, 0)) #[((100, 0), (200, 0), (300,0...))] horizontal #tuples
        temp.append((x * cell_size, 900)) #[((100, 900), (200, 900), (300,900...))] 
        points.append(temp) #append temp likst - cretaes x cooordinates
    print(points)
    return points


#General Sudoku Algorithm Logic # start from stack.
SUB_GRID_SIZE = 3
GRID_SIZE = SUB_GRID_SIZE * SUB_GRID_SIZE #3x3
# pattern for a baseline valid solution
def pattern(row_num: int, col_num: int) -> int:
    return (SUB_GRID_SIZE * (row_num % SUB_GRID_SIZE) + row_num // SUB_GRID_SIZE + col_num) % GRID_SIZE #return whole expression.

# randomize rows, columns and numbers (of valid base pattern)
def shuffle(samp: range) -> int: 
    return sample(samp, len(samp)) #return random sample of the range of numbers

def create_grid(sub_grid: int) -> list[list]: #creates 9x9 grid filled with random numbers.
    row_base = range(sub_grid)
    rows = [g * sub_grid + r for g in shuffle(row_base) for r in shuffle(row_base)] #randomize rows
    cols = [g * sub_grid + c for g in shuffle(row_base) for c in shuffle(row_base)] #randomize columns
    nums = shuffle(range(1, sub_grid * sub_grid + 1)) #randomize numbers 1-9 
    return [[nums[pattern(r, c)] for c in cols] for r in rows] #return the grid with random numbers 2d list.
###end of algo from stack 

#Removes the numbers from the grid.
def remove_numbers(grid: list[list]) -> None: #sets numbers to 0.
    num_of_cells = GRID_SIZE * GRID_SIZE #total number of cells in the grid 81
    empties = num_of_cells * 3 // 7 #the lower the division number the harder the game. LOWEST IS 4.
    for i in sample(range(num_of_cells), empties):
        grid[i // GRID_SIZE][i % GRID_SIZE] = 0 #set the cell to 0.
    
    

class Grid: 
    def __init__(self, font):
        #creat 1 propetry
        self.cell_size = 100 #size of each cell is 100x100
        self.num_x_offset = 35 #offset for the numbers in the grid
        self.num_y_offset = 12 #offset for the numbers in the grid
        self.line_coordinates = create_line_coordinates(self.cell_size)#line coordinates
        self.grid = create_grid(SUB_GRID_SIZE) #create the grid with random numbers
        remove_numbers(self.grid) #remove numbers from the grid to create a playable game
        self.occupied_cell_coordinates = self.pre_occupied_cells()
        print(self.occupied_cell_coordinates)

        self.game_font = font #font for the numbers in the grid


    def pre_occupied_cells(self) -> list[tuple]: #gathers the x and y for all initials o occupied cells.
        occupied_cell_coordinates = []
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.get_cell(x, y) != 0: #only draw numbers that are not 0
                    occupied_cell_coordinates.append((x, y)) #append the coordinates of the cell to the list
        return occupied_cell_coordinates #return the list of tuples


#private methods to draw lines and numbers in the grid.
    #draw lines method
    def __draw_lines(self, pg, surface) -> None:
        for index, point in enumerate(self.line_coordinates):
            pg.draw.line(surface, (0, 50, 0), point[0], point[1]) 
            #drawing the subgrids so the big 3x3 boxes.
            if index == 2 or index == 5 or index == 10 or index == 13: #where box begins
                pg.draw.line(surface, (177, 156, 180), point[0], point[1])
            else:
                pg.draw.line(surface, (0, 50, 0), point[0], point[1])

    def __draw_numbers(self, surface) -> None:
        ##drawing grid number
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.get_cell(x, y) != 0: #only draw numbers that are not 0
                    text_surface = self.game_font.render(str(self.get_cell(x, y)), False, (108, 37, 75)) #white color
                    surface.blit(text_surface, (x * self.cell_size +  self.num_x_offset, y * self.cell_size + self.num_y_offset)) #positioning the numbers in the grid


##ADDING THIS NUMBERS TO THE GRID.
#public automatically draw lines and numbers in one method
    def draw_all(self, pg, surface):
        self.__draw_lines(pg, surface)
        self.__draw_numbers(surface)

    def get_cell(self, x: int, y: int) -> int:
        return self.grid[y][x] #return the value of the cell at (x, y) 2d list 
    
    def set_cell(self, x: int, y: int, value: int) -> None:
        self.grid[y][x] = value #set the value of the cell at (x, y) 2d list

    def show(self):
        for cell in self.grid:
            print(cell)
            
#testing and creting a grid object.
if __name__ == "__main__":
    grid = Grid()
    grid.show()



