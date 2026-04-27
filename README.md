# README.md for Hauer Music Store Phase III 

## CPS 310 Systems Analysis

### Department of Computer Science, University of Dayton

### Instructor: Dr. Raghava Gowda

# Team Project 

## Hauer Database

#### Member 1: Anastasia Butler <butlera14@udayton.edu>

#### Member 2: Brandon Kennel <kennelb2@udayton.edu>

#### Member 3: Scott Chee-wah <cheewahs1@udayton.edu>

This file should be written in the Markdown syntax, which can be found here: https://confluence.atlassian.com/bitbucketserver/markdown-syntax-guide-776639995.html

# Introduction

For CPS 310 System Analysis we were taked with designing a system for a database and diagramming how things interact with one another. This code is the implimentation of the systems working with one another in order to make an overall working structured system as stated in Phase III's instructions. 

In our team's case we are focused on how the music store, Hauer Music, fuctions relating to their procedures storing employee information, product information, and otherwise storage of information. This is focused on how each of these components work with one another such as the customer checking out a product and how that would impact the stock of an item, or the process of adding an employee to the roster as stated in the use case diagrams.  

# Design

The design of our system is based on Phases I&II in which we developed the idea that we planned on focusing on, the structure of a store system such as Hauer Music, the development of the usecase diagrams for interactions with the system, and overall diagrams done such as the overall class & ER diagrams when looking at how the system interacts based on the inputted information and task given by the user. 

# Implementation

In implementing the project we started off with the basic Django framework, then from there we made the project look more stylized once the bare bones was figured out in order to ensure things go more smoothly. We refered to our diagrams in order to ensure our webprogram was flowing the way it should be flowing.

# User guide

Start Server:
- cd HauerMusicStore
- python manage.py runserver 

Create new page:
- create a view to pull data from database and send it to the page in app/views.py
- create a url for the webpage in app/urls.py
- create html file in app/templates/
- Headers and footers are universal and are stored in template/includes
- If a page needs a unique header or footer, just remove the Django template statement
  
Close Server:
- In terminal press Ctrl + C
  
Open Admin Portal:
- Go to http://127.0.0.1:8000/admin/
- User: admin
- Password: admin
  
Open Site:
- Go to http://127.0.0.1:8000/PAGENAME
- Use the urls in app/urls.py


