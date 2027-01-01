# Drive Tracker
Python program using the Google Maps API and predetermined locations to provide an accurate dataset of travelled locations. Useful for taxes I guess. 

## How to use a venv (for forgetful developers a.k.a. me)
1. Run `source .venv/bin/activate` to activate the venv
2. Run `deactivate` to deactivate the venv

## How to use the program
Create a file with all the locations on your desktop called locations.csv. It must be formatted `Name,Address,City,Province/State,Country` for the program to work.
Run the program, and select the two locations you're traveling between. When you select calculate, the distance will be calcuated and the date, locations, and distance will be saved to an output file located on the desktop called output.csv. If there's already a file there, it will append to the end of the file. So you can use the program multiple times and still have all the information saved in a single file.

## AI Usage Disclosure
This program wasn't significantly vibe coded but was significantly AI assisted.

## Credits
