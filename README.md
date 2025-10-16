# **Carbon Footprint Tracker**

## **Proponent**
**Jean Carlo Floreta – BSCS**

---

## **Project Overview**
The **Carbon Footprint Tracker** is a simple Python-based application that helps users monitor and calculate their estimated carbon footprint based on their daily activities.  
It aims to promote environmental awareness by showing how lifestyle choices impact the environment.  
This project was developed using Python and PyQt6 for the graphical user interface.

---

## **Features**
- Add and track daily activities with estimated carbon emissions  
- Automatically record the date and time of each entry  if no date is received from the user
- Display all records in a clear, organized table with ascending order, latest on top and previous record in on the bottom
- Calculate total carbon footprint  
- Clean and user-friendly GUI design with simple icons and visuals  

---

## **Code Design and Structure**
ain application folder containing all the core files of the project.

**core/**
- **database.py** – Handles database connection and setup (creates tables, manages SQLite connection).  
- **styless.qss** – Contains custom Qt style sheet definitions for GUI elements (colors, fonts, and button styles).

**features/**

Handles the logic and structure related to the carbon tracking system.
- **models.py** – Defines data models or classes (e.g., how a carbon record is represented).  
- **repository.py** – Manages database operations (add, update, delete, retrieve records).  
- **service.py** – Contains core business logic that connects the UI and database layer.  
- **view.py** – Manages how data is displayed or updated in the interface.  
- **carbon_tracker.db** – SQLite database file that stores all recorded activities and their carbon values.  

**image/**
Folder for additional images or icons used in the app.

**shell/**
- **main_window.py** – Main GUI window class. Handles layout, widgets, and event logic (buttons, table updates, etc.).  
- **carbon_tracker.db** – Another local database file used for testing or separate storage.

**Main Entry**
- **main.py** – The entry point of the application. Initializes the PyQt6 app, loads the main window, and applies the style sheet.

**assets/**

Contains all images and message box screenshots used for the interface or documentation.


---

## **Screenshots** 
- Main interface of the Carbon Footprint Tracker
![Main Interface](assets/interface.png)

- Example of record table displaying activity data
![Records](assets/records.png)
- Success message box when adding a record
![add](assets/recordaddedsuccessmessage.png)
- No amount error box
![amounterror](assets/noamounterror.png)
- Warning box telling to select an ID to update
![selectidtoupdate](assets/selectrecordupdate.png)
- Success message box when updating a record
![update](assets/recordupdatedsuccessmessage.png)
- Warning box telling to select an ID to delete
![selectidtodelete](assets/selectrecorddelete.png)
- Deleting record confirmation
![confirmdelete](assets/deletingrecordconfirmation.png)
- Success message box when deleting a record
![delete](assets/recorddeletedsuccessmessage.png)
---

## **How to Run the Program**
1. Make sure **Python 3.12.5** is installed on your computer. 
2. Install the required library using the command:  
   ```bash
   pip install PyQt6
