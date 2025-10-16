import time

def countdown(total_time):
    now = time.time()
    end = now + total_time
    
    while time.time() < end:
        left_time = end - time.time()
        percentage = (left_time / total_time) * 100
        
        if percentage > 5:
            interval = (percentage / 100) * 4
        else:
            interval = 0.2
        
        print(f"{interval:.1f}\n", end="", flush=True)#this is to see the result clearly
        time.sleep(interval)
    
    print("\nOver!")

#Test for 40 seconds
countdown(40)