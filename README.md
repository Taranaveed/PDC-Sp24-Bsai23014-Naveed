Sitara Naverd | Bsai23014

# PDC Assignment 2: Building Resilient Distributed Systems

## Overview
This repository contains the implementation for **Problem 1 (Synchronization)** as part of the Parallel and Distributed Computing assignment. I have implemented an **Optimistic Concurrency Control (OCC)** mechanism to prevent the "Lost Update" anomaly in a distributed full-stack environment.

## Requirements
To run this project, you need Python installed along with the following libraries:
- `fastapi`
- `uvicorn`
- `requests`

You can install them using:
`pip install fastapi uvicorn requests`

**How to Run**

 Follow these steps to run the project in your local environment:

1. Activate the Virtual Environment
Open terminal in the project root and run:

`.\venv\Scripts\Activate.ps1`

2. Start the FastAPI Server
   
Once the environment is active, run:

`uvicorn main:app --reload`

Note: The server will be available at http://127.0.0.1:8000.

4. Run the Simulation Test
   
Open a second terminal window, activate the environment, and run:

`python test_sync.py`
 
