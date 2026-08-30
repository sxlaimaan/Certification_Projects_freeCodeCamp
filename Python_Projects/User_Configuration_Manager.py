test_settings = {
    "theme": "dark",
    "language": "english",
    "notifications": "enabled",
    "volume": "high",
    "autosave": "enabled"
}
def add_setting(settings, pair):
    key, value = pair
    
    key = key.lower()
    value = value.lower()

    pair = (key, value) #converted key, value & pair to lowercase

    if key in settings: #Error
        return (f"Setting '{key}' already exists! Cannot add a new setting with this name.") 
    
    else:   #add setting
        settings[key] = value
        return (f"Setting '{key}' added with value '{value}' successfully!")

def update_setting(settings, pair):
    key, value = pair

    key = key.lower()
    value = value.lower()
   
    pair = key, value   #convert to lower again

    if key in settings: #update
        settings[key] = value
        return (f"Setting '{key}' updated to '{value}' successfully!")

    else:   #Error
        return (f"Setting '{key}' does not exist! Cannot update a non-existing setting.")

def delete_setting(settings, key):
    key = key.lower()

    if key in settings:
        settings.pop(key)
        return (f"Setting '{key}' deleted successfully!")
    
    else:   #Error
        return (f"Setting not found!")


def view_settings(settings):
    if not settings:
        return "No settings available."
    
    else:
        title = "Current User Settings:"
        setting_list = ""
       
        for key, value in settings.items():
           setting_list += (f"{key.capitalize()}: {value}\n") #concatenating settings to setting_list line by line
        
        return (f"{title}\n{setting_list}")
        #Formatting correctly    



#Testing code
print(add_setting(test_settings, ('Sell', 'Buy')))

print(update_setting(test_settings, ('Sell', 'Buy')))

print(delete_setting(test_settings, ('Sell')))
    
print(view_settings(test_settings))
