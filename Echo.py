import speech_recognition   
import pyttsx3             
import pywhatkit           
import wikipedia        
import webbrowser       
import datetime         
import os              
import pyautogui      
import speech_recognition as sr  
import time          
import subprocess 
from bs4 import BeautifulSoup
import requests
import psutil
import pyjokes
import pytz
import geocoder
import pygame

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)
engine.setProperty("rate", 170)

pygame.mixer.init()  
def speak(audio):
    print(audio)
    engine.say(audio)
    engine.runAndWait()

remembered_messages = [] 

# Password function
for i in range(3):
    a = input("Enter Password to open echo :- ")
    pw_file = open("password.txt", "r")
    pw = pw_file.read()
    pw_file.close()
    if a == pw:
        speak("Hello! Password accepted. How can I assist you today?")
        break
    elif i == 2 and a != pw:
        speak("Too many incorrect attempts. Exiting program.")
        exit()
    elif a != pw:
        print("Incorrect password. Try again.")  

api_key = '2bc6e0a996aa4692a3822d236daa97ea'        

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)
    try:
        print("Understanding...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query

query = takeCommand().lower()





def wishMe():

    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")   

    else:
        speak("Good Evening!")  

    speak("I am echo!  how may I help you")


def set_alarm_with_ringtone():
    r = sr.Recognizer()

    speak("What hour would you like to set the alarm?")
    while True:
        hour = input("Enter the hour (0-23): ")
        if hour.lower() == "cancel":
            speak("Alarm setting canceled.")
            return
        if hour.isdigit() and 0 <= int(hour) <= 23:
            break
        else:
            speak("Please specify a valid hour (0-23).")

    speak("What minute would you like to set the alarm?")
    while True:
        minute = input("Enter the minute (0-59): ")
        if minute.lower() == "cancel":
            speak("Alarm setting canceled.")
            return
        if minute.isdigit() and 0 <= int(minute) <= 59:
            break
        else:
            speak("Please specify a valid minute (0-59).")

    alarm_time = f"{hour}:{minute}"

    pygame.mixer.init()  
    pygame.mixer.music.load("iphone_alarm.mp3")  
    speak(f"Alarm set for {alarm_time}. You will be notified.")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if current_time == alarm_time:
            speak("Alarm! Wake up!")
            
            pygame.mixer.music.play() 
            break
        time.sleep(60)


def schedule_task():
    speak("What's your schedule for today?")
    schedule = takeCommand()  
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    
 
    with open(f"{date}_schedule.txt", "a") as file:
    
        file.write(schedule + "\n")
    
    speak("Schedule saved successfully.")


pygame.mixer.init()

def show_schedule():
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    schedule_file = f"{date}_schedule.txt"
    
    if os.path.exists(schedule_file):
        with open(schedule_file, "r") as file:
            schedule = file.read()
            if schedule:
             
                subprocess.Popen(['notepad.exe', schedule_file])
                
                # Play a ringtone
                pygame.mixer.music.load("notification.mp3.wav")
                pygame.mixer.music.play()
                
                speak(f"Here's your schedule for today:\n{schedule}")
            else:
                speak("You haven't scheduled anything for today.")
    else:
        speak("You haven't scheduled anything for today.") 

def delete_schedule():
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    schedule_file = f"{date}_schedule.txt"
    
    if os.path.exists(schedule_file):
        os.remove(schedule_file)
        speak("Your schedule for today has been deleted.")
    else:
        speak("You don't have a schedule for today to delete.")         


def get_temperature(query):
    if "temperature" in query:
        speak("Sure, in which city would you like to know the temperature?")
        city = takeCommand() 
        search = f"temperature in {city}"
        url = f"https://www.google.com/search?q={search}"
        r = requests.get(url)
        
        data = BeautifulSoup(r.text, "html.parser")
        temperature_element = data.find("div", class_="BNeawe")
        
        if temperature_element:
            temperature = temperature_element.text
            speak(f"The current temperature in {city} is {temperature}")
        else:
            speak(f"Sorry, I couldn't find the temperature for {city}. Please try again.")
    else:
        speak("I'm not sure what you're asking about the temperature. Could you please be more specific?")


def cpu():
       cpu=str(psutil.cpu_percent())  
       print(cpu) 
       speak(f"you have used{cpu} of cpu.")
       battery=psutil.sensors_battery().percent
       speak(f"you have used{battery} of battter.")  



def get_indian_news():
    url = 'https://newsapi.org/v2/top-headlines'
    params = {
        'country': 'in',
        'apiKey': api_key,
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        articles = data['articles']
        news_list = [(article['title'], article['source']['name']) for article in articles]
        return news_list
    else:
        return None
    

def jokes():
    my_joke = pyjokes.get_joke('en',category='neutral')
    print(my_joke)
    speak(my_joke)

def date():
       t_date =datetime.datetime.now(tz=pytz.timezone('asia/kolkata'))
      # print(t_date.strftime('  %D %B, of %Y' ))
       speak(t_date.strftime( ' %D %B, of %Y' ))   


def get_current_location():
    try:
        location = geocoder.ip('me')
        area = location.city
        city = location.city
        state = location.state
        postal_code = location.postal

        location_str = f"You are in {area}, {city}, {state}, {postal_code}"

        return location_str
    except Exception as e:
        print("Error getting location:", str(e))
        return None        

if __name__ == "__main__":
    while True:
        query = takeCommand().lower()

        if 'wake up' in query or 'breakup' in query or 'wakeup' in query:       
         
             wishMe()
            
        elif 'set alarm' in query:
            set_alarm_with_ringtone()

        elif 'wikipedia' in query:
                        speak('Searching Wikipedia...')
                        query = query.replace("wikipedia", "")
                        results = wikipedia.summary(query, sentences=2)
                        speak("According to Wikipedia")
                        print(results)
                        speak(results)
                        


        elif 'open youtube'  in query or 'open utube' in query  or 'open utub' in query:
            webbrowser.open("youtube.com")

        elif 'search youtube'in query or 'search on youtube' in query or 'on youtube' in query:
                    result= query.replace("search youtube for", "")  
                    result= query.replace("search on youtube", "")  
                    result= query.replace("on youtube", "")
                    result= query.replace("play", "") 
                    result= query.replace("search","")  
                    webbrowser.open('https://www.youtube.com/results?search_query='+result)


                    speak("playing video! enjoy the video mam")
                    pywhatkit.playonyt(result)
                    speak("playing first video")

            
        elif "pause" in query:
            pyautogui.press("k")
            speak("video paused")
    
        elif "mute" in query:
            pyautogui.press("m")
            speak("video muted")

        elif "volume up" in query:
            from key import volumeup
            speak("Turning volume up,mam")
            volumeup()
        elif "volume down" in query:
            from key import volumedown
            speak("Turning volume down, mam")
            volumedown()    

        elif 'open google' in query:
                    webbrowser.open("google.com")

        elif 'search google' in query or'search on google' in query or 'on google'  in query:
            import wikipedia as googlescrab
            
            query = query.replace("search google", "")
            query = query.replace("search on google", "")
            query = query.replace(" on google", "")
            query = query.replace("what", "")
            speak("this is what i found on web")

            try:
                pywhatkit.search(query)
                result = googlescrab.summary(query, 2)
                speak(result)
            except:
                speak("no speakable data available")

        elif ' time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"mam, the time is {strTime}")

     
        elif 'hello echo' in query or  'hello echom' in query or 'hello ech' in query or 'hey!'in query or 'whatsup' in query or 'hey whats up' in query or 'hey' in query or 'hello' in query or 'hi' in query:
                    speak("Hello mam, how are you ?")
        elif 'i am fine' in query or 'fine' in query or 'good' in query or 'i am good'in query or 'great' in query or 'awesome' in query:
                    speak("that's great, mam")

        elif 'not good' in query or 'not well' in query:
                    speak('what happened')

        elif 'i am sick' in query:
                   speak("you should go to hospital")

        elif 'i am tire' in query or 'tired' in query:
                  speak("i think you should take rest") 

        elif 'i am bore' in query or ' just bore'  in query or 'i am little bore' in query:
                 speak ('oh!  tell me how can i help you to make you fresh' )        

        elif 'how are you' in query:
                    speak("Perfect, mam")
        elif 'thank you' in query or 'thank u' in query or 'thank' in query or 'thanks' in query:
                 speak("you are welcome, mam") 

        elif  'who created you' in query or 'who is your creator'  in query:
                speak("I'm created by rashi nile using python language.")    

        elif "who are you" in query or "tell me about yourself" in query:
                speak(" hello! myself echo!,  i am  AI assistance created by Rashi, tell me how  can i help you?,")

        elif "can you be my  boyfriend" in query or 'can you be my betterhalf' in query or ' can we be in a relationship' in query or 'be my boyfriend' in query or  'boyfriend' in query:
                 speak("I'm flattered , but I'm just a virtual friend here to have fun")  

        elif "echo" in query or 'echom' in query or 'ech' in query or 'eeco' in query :
                 speak("yes mam ")    

        elif "sorry" in query or 'i am sorry' in query or 'i am so sorry' in query:
                 speak(" its ok  ! ")  

       
        elif "sleep" in query or  "slip" in query or "exit" in query:
                speak("Going to sleep,mam")
                exit()   #built-in function                  


        elif "shutdown the system" in query:
                speak("good bye ")
                
                os.system("shutdown /s /t 1")
                break      
        elif "restart" in query:
                speak("ok")
                
                os.system("shutdown /r /t 1")

                
                break             
        elif "click my photo" in query:
                    pyautogui.press("super")
                    pyautogui.typewrite("camera")
                    pyautogui.press("enter")
                    pyautogui.sleep(2)
                    speak("SMILE")
                    pyautogui.press("enter")
                    
        elif "screenshot" in query:
            timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")  # Add timestamp to make filenames unique
            filename = f"screenshot_{timestamp}.jpg"
            
            im = pyautogui.screenshot()
            im.save(filename)
            
            speak(f"Taking screenshot. The screenshot is saved in {filename}")     

        elif "change password" in query:
            speak("What's the new password")
            new_pw = input("Enter the new password\n")
            new_password = open("password.txt","w")
            new_password.write(new_pw)
            new_password.close()
            speak("Done mam")
            speak(f"Your new password is{new_pw}") 

        hour = int(datetime.datetime.now().hour)
        if "afternoon" in  query and hour>=0 and hour<12:
            speak(" its Morning!")
        elif "evening" in  query and hour>=0 and hour<12:
            speak(" its Morning!")
        elif "morning" in  query and hour>=0 and hour<12:
            speak("  have a good day !")    


        elif  "morning" in query  and hour>=12 and hour<18:
            speak(" its  Afternoon!")
        elif  "evening" in query  and hour>=12 and hour<18:
            speak(" its  Afternoon!")  
        elif  "afternoon" in query  and hour>=12 and hour<18:
            speak(" have a good day!")          


        elif  "morning" in query  and hour>=18 and hour<24:
             speak(" its evening")
        elif  "afternoon" in query  and hour>=18 and hour<24:
             speak(" its evening")  
        elif  "evening" in query  and hour>=18 and hour<24:
             speak(" have a good day")    

        elif "night " in  query :
             speak("good night")
             exit() 


        elif  "say" in  query or "bolo" in query or  "se" in query:
            result = query.replace("say", "").replace("bolo", "").replace("se","")

 

        if "schedule my day" in query:
            schedule_task()

        elif "show my schedule" in query:
            show_schedule()   

        elif "delete my schedule" in query:   
            delete_schedule() 



        elif "remember that" in query:
            remember_message = query.replace("remember that", "").strip()
            speak("You told me to " + remember_message)
            remembered_messages.append(remember_message)
            remember = open("Remb.txt", "a")
            remember.write(remember_message + '\n') 
            remember.close()
        elif "delete that remember message" in query:
            if remembered_messages:
                parts = query.split("delete that remember message")
                message_to_delete = parts[1].strip()
                if message_to_delete in remembered_messages:
                    remembered_messages.remove(message_to_delete)
                  
                    with open("Remb.txt", "w") as file:
                        file.write("\n".join(remembered_messages))
                    speak("I have deleted the remembered message: " + message_to_delete)
              
            else:
                speak("I don't have any remembered messages to delete.")
        elif "what do you remember" in query:
            if remembered_messages:
                remembered_text = "\n".join(remembered_messages)
                speak("You told me to remember the following:\n" + remembered_text)
            else:
                speak("I don't have any remembered messages.")



        elif "temperature" in query:
            get_temperature(query) 


        elif "joke" in query:
               jokes()

        elif "today date" in query:
               date()       


        elif  "battery" in query:
               cpu() 

        elif 'news' in  query:
            news = get_indian_news()
            if news:
             print("Here are the top Indian news headlines:")
            for index, (title, source) in enumerate(news[:2], start=1):
                print(f"{index}. {title} - {source}")
                speak(f"Headline {index}: {title}")
            else:
             speak("Sorry, I couldn't fetch the news at the moment. Please try again later.")   

        elif "what is my location" in query:
                location_info = get_current_location()
                if location_info:
                    speak(location_info)
                else:
                    speak("Sorry, I couldn't determine your location at the moment.")                           

                                       
                                         
            

