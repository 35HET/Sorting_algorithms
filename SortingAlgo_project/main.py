import pygame
import random
import sorting_algos as algo
import app_states
from app_states import MenuState, SortingState
import sys

pygame.init()
pygame.font.init()
FONT = pygame.font.SysFont(None, 36)

config = {
    "algorithm": "insertion",
    "fps": 60,
    "size": 100
}

state = MenuState(config)

current_algo = None
NUMBERS = []

WIDTH, HEIGHT = 1080, 720
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
logo = pygame.image.load(
    app_states.resource_path("assets/algo_logo.png")
).convert_alpha()
pygame.display.set_caption("Sort it Out")

FPS = 120
EDGE_MARGIN, BOTTOM_MARGIN, TOP_MARGIN = 50, 10, 90

geom = None

def make_algorithm(name):
    algorithms = {
        "Bubble Sort": algo.BubbleSort,
        "Insertion Sort": algo.InsertionSort,
        "Selection Sort": algo.SelectionSort,
        "Shell Sort": algo.ShellSort,
        "Merge Sort": algo.MergeSort,
        "Heap Sort": algo.HeapSort,
        "Quick Sort": algo.QuickSort,
        "Radix Sort": algo.RadixSort
    }
    return algorithms[name]()

def clear_sorting_state():
    global geom, NUMBERS, current_algo

    geom = None
    NUMBERS = []
    current_algo = None


def main():
    global state, geom, current_algo, FONT

    run = True
    clock = pygame.time.Clock()

    while run:
        clock.tick(config["fps"])

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            
            if isinstance(state, MenuState): 
                if event.type == pygame.KEYDOWN and event.key == 13:
                    action = "start"
                                    
                else:
                    action = state.handle_input(event)

                if action == "start":
                    NUMBERS, geom = state.start_sorting(
                        WIDTH,
                        HEIGHT,
                        (EDGE_MARGIN, BOTTOM_MARGIN, TOP_MARGIN) 
                    )
                    current_algo = make_algorithm(config["algorithm"])
                    state = SortingState(current_algo)

            elif isinstance(state, SortingState):
                if event.type == pygame.KEYDOWN:
                    if event.key == 32: #SPACE
                        state.toggle_pause()
                    
                    elif event.key == 114: #R
                        random.shuffle(NUMBERS)
                        state.reset(NUMBERS)

                    elif event.key == 27: #ESCAPE
                        state = MenuState(config)
                        clear_sorting_state()
                        
        if isinstance(state, MenuState):
            state.draw(WIN)

        if isinstance(state, SortingState):
            state.update(NUMBERS)
            state.draw(WIN, NUMBERS, geom, FONT)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()