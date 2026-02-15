"""
MMP""MM""YMM                      `7MM                  mm                              
P'   MM   `7                        MM                  MM                              
     MM  ,pW"Wq.`7MM  `7MM  ,p6"bo  MMpMMMb.  ,pP"Ybd mmMMmm ,pW"Wq.`7MMpMMMb.  .gP"Ya  
     MM 6W'   `Wb MM    MM 6M'  OO  MM    MM  8I   `"   MM  6W'   `Wb MM    MM ,M'   Yb 
     MM 8M     M8 MM    MM 8M       MM    MM  `YMMMa.   MM  8M     M8 MM    MM 8M"""""" 
     MM YA.   ,A9 MM    MM YM.    , MM    MM  L.   I8   MM  YA.   ,A9 MM    MM YM.    , 
   .JMML.`Ybmd9'  `Mbod"YML.YMbmd'.JMML  JMML.M9mmmP'   `Mbmo`Ybmd9'.JMML  JMML.`Mbmmd' 
"""

# This program can be used to explore categories on wikipedia.

from search import search

def main():
    looping = True

    # get the initial prompt (searching for categories)
    page, prompt = (
        search,
        'Please enter the name of a Wikipedia category you would like to search for:'
    )

    while looping:
        print(prompt)
        command = input()
        output, looping, page, prompt = page(command)
        print(output)

if __name__ == "__main__":
    main()
