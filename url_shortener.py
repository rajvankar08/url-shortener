import pyshorteners

def shorter_url(long_url):
    try:
        s = pyshorteners.Shortener()
        short_url = s.tinyurl.short(long_url)
        print(f"Shorted URL : {short_url}")
        print("------------------------------")
    except:
        print("Invalid URL or Internet problem!")
        print("------------------------------")

status = True

while status:
    link = input("Enter long URl : ")
    shorter_url(link)

    choice = True 
    
    while choice:
        your_choice = input("Do you want to continue? Press 'y' for yes or 'n' for no : ")

        print("------------------------------")

        if your_choice == 'y' or your_choice == 'yes':
            choice = False

        elif your_choice == 'n' or your_choice == 'no':
            print("--Thank you for using our Application--")
            choice = False
            status = False
            
        else:
            print("(Select proper option)")

