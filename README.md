# CS 340 – Client/Server Development

## Project Overview

This repository contains my work from CS 340 at Southern New Hampshire University. For this project, I developed a Python CRUD module and an interactive MongoDB dashboard for Grazioso Salvare, an organization that identifies potential search-and-rescue dogs using animal shelter data.

## How do you write programs that are maintainable, readable, and adaptable?

I try to keep my programs organized by separating different responsibilities into reusable components. In Project One, I created a Python CRUD module that handles database operations. I reused that module in Project Two to connect the dashboard to MongoDB without rewriting the database logic.

This approach made the dashboard easier to maintain and troubleshoot because the database operations were separate from the user interface. In the future, I could reuse the CRUD module for other applications that need to store, retrieve, update, or delete records.

## How do you approach a problem as a computer scientist?

I approach problems by reviewing the requirements, breaking the work into smaller tasks, and testing each component before moving forward. For the Grazioso Salvare project, I started by setting up the database, creating the CRUD functionality, and then developing the dashboard and its interactive features.

This project was different from some of my previous assignments because I had to connect multiple technologies into one working application while meeting specific client requirements. In future projects, I would continue using incremental development, testing, and debugging to ensure each part works correctly before integrating everything.

## What do computer scientists do, and why does it matter?

Computer scientists develop solutions that help people and organizations solve problems through technology. This includes designing software, managing data, improving existing systems, and making information easier to access.

My work on the Grazioso Salvare dashboard demonstrates how software can turn a large dataset into useful information. Instead of searching through thousands of animal records manually, users can filter dogs by rescue-training criteria and view the results through an interactive table, chart, and map. This helps organizations make more informed decisions while saving time.

## Technologies Used

- Python and PyMongo
- MongoDB
- Dash and JupyterDash
- Plotly
- Dash Leaflet
- Pandas
- JupyterLab
