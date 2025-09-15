import time
import os

lyrics = [
    "I could walk you by, and I'll tell without a thought💭",
    "You'd be mine, would you mind if I took your hand tonight?🌞",
    "Know you're all that I want this life",
    "",
    "I'll imagine we fell in love💞",
    "I'll nap under moonlight skies with you",
    "I think I'll picture📷 us, you with the waves",
    "The ocean's colors on your face🎨",
    "I'll leave my heart❤️  with your air",
    "So let me fly with you🕊️",
    "Will you be forever with me💐?",
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_lyrics(lyrics):
    clear_screen()
    print("Yung Kai - Blue lyrics\n")
    for i, line in enumerate(lyrics, start=1):
        
        if i == 3:
            time.sleep(1)  
        elif i == 4:
            time.sleep(2)   
        elif i == 5:
            typing_speed = 0.06
        elif i == 6:
            typing_speed = 0.05
        elif i == 7:
            typing_speed = 0.07
        elif i == 10:
            typing_speed = 0.12
        else:
            typing_speed = 0.09
        
        
        for j, char in enumerate(line):
            print(char, end='', flush=True)
            time.sleep(typing_speed)

            if i == 11 and line[:j+1].endswith("forever"):
                time.sleep(2)  

        print()
        time.sleep(1.2)

if __name__ == "__main__":
    display_lyrics(lyrics)
