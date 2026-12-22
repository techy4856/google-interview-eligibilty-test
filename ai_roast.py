import time
import random

phrases = [
    "sudo rm -rf /"
    "rtx 5050 goes brr"
    "google hire me plzzz"
    "i use arch btw"

]

target = random.choice(phrases)

print("\n--- GOOGLE INTERVIEW SPEED TEST ---")
print("Type this exact phrase as fast as you can :\n")
print (f"    >>> {target}     <<<\n")

input("Press ENTER when you're ready...")
start_time = time.time()

typed = input("\nGO: ")
end_time = time.time()

elapsed = round(end_time - start_time, 2 )

if typed == target:
    print(f"\nNice! You typed it in {elapsed} seconds.")
    if elapsed < 3.5:
        print("Verdict: Straight to Google HQ. Sundar Pichai calling.")
    else:
        print("Verdict: Accurate, buta bit slow,needs more RGB.")
else:
    print(f"\nTypo! Took {elapsed}s and still missed it, Rejected from Google,back to TCS underpaid mazdoori")     
    
