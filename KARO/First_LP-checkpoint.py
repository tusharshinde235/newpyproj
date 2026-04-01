
def header():
    width=20
    title='To-Do List'
    phash='-'*width
    print(f'{phash}\n{title.center(width)}\n{phash}')
  
def landing_page():
    print(f'1. Add Task \n2. Mark Task Completed \n3. Display \n4. Exit\n')
    choise=int(input('Enter your choise from above options: '))
    return choise