
# 🛡️ TrinetraAI – Intelligent Safety System

### Design and Development of Smart Wristband with Real-Time Location Tracking and Emergency Alert Systems

_ESP32-based smart safety wristband integrating IoT and Machine Learning to provide real-time location tracking, health monitoring, voice distress detection, and emergency alerts for women and children._

##  Table of Contents

- <a href="#project-overview">Project Overview</a>
- <a href="#problem-statement">Problem Statement</a>
- <a href="#objectives">Project Objectives</a>
- <a href="#dataset">Dataset</a>
- <a href="#tools-technologies">Tools & Technologies</a>
- <a href="#hardware-components">Hardware Components</a>
- <a href="#methodology">Methodology</a>
- <a href="#system-architecture">System Architecture</a>
- <a href="#Flow Diagram">Flow Diagram</a>
- <a href="#key-features">Key Features</a>
- <a href="#guardian-dashboard">Guardian Dashboard</a>
- <a href="#police-portal">Police Portal</a>
- <a href="#machine-learning-model">Machine Learning Model</a>
- <a href="#results-performance">Results & Performance</a>
- <a href="#how-to-run">How to Run This Project</a>
- <a href="#limitations">Limitations</a>
- <a href="#conclusion">Conclusion</a>
- <a href="#future-scope">Future Scope</a>
- <a href="#team-members">Team Members & Project Guide</a>

---

<h2 id="project-overview"> Project Overview</h2>

TrinetraAI is an intelligent safety monitoring system designed for women and children. It combines an ESP32-based smart wristband with Machine Learning and web-based monitoring applications.

The system follows a profile-based safety monitoring approach:
-Child Profile: Focuses on real-time location monitoring and geofencing to help guardians monitor a child's movement.
-Woman Profile: Focuses on voice distress detection, heart rate monitoring, and manual SOS alerts.

The wristband collects relevant sensor data and sends information to the backend for processing and monitoring. The connected Guardian Dashboard and Police Portal provide interfaces for viewing location and emergency information.

---

<h2 id="problem-statement"> Problem Statement</h2>

Women and children may face emergency situations where immediate assistance is difficult to access. Traditional safety solutions often depend on smartphones and manual interaction.
There is a need for an accessible and intelligent safety system that can monitor location, identify potential distress situations, and notify guardians through an integrated monitoring platform.
TrinetraAI aims to address this problem using IoT, GPS tracking, sensor-based monitoring, and Machine Learning.

---

<h2 id="objectives"> Project Objectives</h2>

- Develop an ESP32-based wearable safety device.
- Enable real-time GPS location tracking.
- Monitor heart rate using a health sensor.
- Detect voice-based distress situations.
- Provide manual emergency alerts through an SOS button.
- Implement geofencing for child safety monitoring.
- Develop a Machine Learning model for safety condition classification.
- Provide connected Guardian Dashboard and Police Portal applications.

---

<h2 id="dataset"> Dataset</h2>

A synthetic dataset containing **8,000 samples** was created for training and evaluating the Machine Learning model.

### Dataset Details

| Parameter | Details |
|---|---|
| Total Samples | 8,000 |
| Training Data | 6,400 (80%) |
| Testing Data | 1,600 (20%) |
| Data Type | Synthetic Dataset |
| Algorithm | Random Forest Classifier |

Input features include:

- Heart rate
- Voice status
- Geofence status
- Profile-related information

Target classes:

- SAFE
- VOICE_DISTRESS
- HIGH_HEART_RATE
- GEOFENCE_BREACH
- CRITICAL_EMERGENCY

---

<h2 id="tools-technologies"> Tools & Technologies</h2>

### Programming Languages
- Python
- JavaScript
- C/C++

### Frontend Development
- React.js
- Vite
- HTML5
- CSS3
- Leaflet.js

### Backend Development
- Node.js
- Express.js
- REST APIs

### Database
- MongoDB
- Mongoose

### Machine Learning & Data Processing
- NumPy
- Pandas
- Scikit-learn
- Random Forest Classifier
- Joblib

### Mapping
- OpenStreetMap
- Leaflet.js

### Development Tools
- Arduino IDE
- Visual Studio Code
- Git
- GitHub

---

<h2 id="hardware-components"> Hardware Components</h2>

The wristband prototype is developed using the following components:
### Hardware Components

| Component | Purpose |
|---|---|
| ESP32-WROOM-32 | Main processing unit |
| MAX30102 | Heart rate and pulse monitoring |
| INMP441 | Digital microphone for audio input |
| NEO-6M GPS | Real-time location tracking |
| SOS Push Button | Manual emergency activation |
| OLED Display | Displaying device information |
| TP4056 Module | Battery charging |
| 3.7V Li-ion Battery | Power supply |
| ON/OFF Switch | Power control |

### Hardware Prototype
![Hardware Prototype](Images/Hardware%20Prototype.png)

### Hardware Setup
![Hardware Setup](Images/Hardware%20Setup.png)

---

<h2 id="methodology"> Methodology</h2>

The project follows these major stages:

1. **Data Collection:** Sensor information is collected through the ESP32 and connected hardware components.
2. **Data Processing:** The collected information is processed by the ESP32 and backend.
3. **Safety Classification:** The Machine Learning model classifies safety conditions based on the available input features.
4. **Location Monitoring:** GPS coordinates are used for location tracking and geofence monitoring.
5. **Emergency Alert:** When an emergency condition is identified or SOS is activated, the system generates an alert.
6. **Web Monitoring:** Relevant information is made available through the Guardian Dashboard and Police Portal.

---

<h2 id="system-architecture"> System Architecture</h2>

The overall system consists of three major layers:

- **Sensing Layer:** Collects information through GPS, heart rate sensor, microphone, and SOS button.
- **Processing Layer:** ESP32 and backend handle sensor information and safety-related processing.
- **Monitoring Layer:** Guardian Dashboard and Police Portal provide access to location and emergency information.

### Data Flow Diagram
`

### System Architecture Diagram
![System Architecture](Images/System%20Architecture.png)
---

### Flow Diagram
![Flow Diagram](Images/Flow%20Diagram.png)

---

<h2 id="key-features"> Key Features</h2>

- **Real-Time GPS Tracking:** Monitors the wearer's geographical location.
- **Heart Rate Monitoring:** Collects heart rate information using MAX30102.
- **Voice Distress Detection:** Uses audio input to identify potential distress conditions.
- **Manual SOS Alert:** Allows the wearer to trigger an emergency alert.
- **Geofencing:** Helps guardians monitor child movement within a defined safe zone.
- **Profile-Based Monitoring:** Provides different monitoring features for women and children.
- **Machine Learning Classification:** Classifies safety conditions based on input data.
- **Emergency Monitoring:** Provides connected web interfaces for guardians and police-side monitoring.

---

<h2 id="guardian-dashboard"> Guardian Dashboard</h2>

The Guardian Dashboard is a web application that allows guardians to monitor the wearer and view important safety information.

### Features

- Wearer profile management.
- Real-time location visualization.
- Safety status monitoring.
- Emergency alert notifications.
- Child geofence management.
- Alert history and status tracking.

### Dashboard Preview
![Guardian Dashboard](Images/Guardian%20Dashboard.png)

---

<h2 id="police-portal"> Police Portal</h2>

The Police Portal is a separate connected web application designed to provide police-side access to emergency information received through the backend.

### Features

- Emergency alert monitoring.
- Access to relevant emergency information.
- Location-related information for reported incidents.
- Support for monitoring and responding to emergency situations.

### Police Portal Preview

![Police Portal](Images/Police%20Portal.png)

---

<h2 id="machine-learning-model">Machine Learning Model</h2>

A Random Forest Classifier is implemented to classify different safety conditions.


### Model Parameters

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of Estimators | 100 |
| Maximum Depth | 10 |
| Training Samples | 6,400 |
| Testing Samples | 1,600 |
| Train-Test Split | 80:20 |
### Model Output Classes

1. SAFE
2. VOICE_DISTRESS
3. HIGH_HEART_RATE
4. GEOFENCE_BREACH
5. CRITICAL_EMERGENCY

### Model Files

- `safety_model.joblib` – Trained Machine Learning model.
- `model_metadata.json` – Model-related metadata.
- `train.py` – Model training script.

### Model Evaluation
![Model Evaluation](Images/Model%20Evaluation.png)

---

<h2 id="results-performance"> Results & Performance</h2>

The Random Forest model was evaluated using the synthetic testing dataset.

### Model Evaluation Results

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 86.67% |
| Weighted Precision | 90.00% |
| Weighted Recall | 86.67% |
| Weighted F1-Score | 84.29% |

These results represent the Machine Learning model's performance on the synthetic test dataset and do not indicate the overall accuracy of the physical hardware system.
The project integrates wearable hardware, Machine Learning, backend services, and two web-based monitoring applications into one safety monitoring solution.

---

<h2 id="how-to-run"> How to Run This Project</h2>
 Prerequisites

- Python
- Node.js and npm
- MongoDB
- Arduino IDE
- Git

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Major project(final)"
```

### Step 2: Setup Machine Learning Model

```bash
cd ml_model

pip install numpy pandas scikit-learn joblib

python train.py
```

### Step 3: Start the Main Backend

Open a terminal:

```bash
cd Backend

npm install
```

Configure the required environment variables and MongoDB connection.

Run the backend using the script specified in `Backend/package.json`.

The main backend uses port `4000`.

### Step 4: Start the Guardian Dashboard

Open another terminal:

```bash
cd Frontend

npm install

npm run dev
```

### Step 5: Start the Police Portal

Navigate to the Police Portal directory:

```bash
cd Police_Portal

npm install
```

Configure the required environment variables and start the application using the scripts available in its `package.json`.

If the Police Portal has separate frontend and backend folders, install and run each separately using their respective package.json scripts.

### Step 6: Hardware Setup

- Connect the sensors and modules to the ESP32.
- Open the hardware code using Arduino IDE.
- Select the appropriate ESP32 board and COM port.
- Upload the code to the ESP32.
- Power on the wristband and verify the connections.

### Note

- Ensure MongoDB is running before starting the backend.
- Configure the required API URLs and environment variables.
- Hardware-dependent features require the physical ESP32 wristband and connected sensors.

---

<h2 id="limitations"> Current Limitations</h2>

- The current prototype does not include GSM-based communication.
- The Machine Learning dataset is synthetic and can be expanded using real-world data.
- Hardware-dependent features require the physical wristband.
- The physical hardware prototype was submitted to the college as part of the academic project submission requirements and is currently unavailable for physical demonstration or testing by repository users.

The available source code, Machine Learning implementation, software applications, and project documentation can still be explored.

---

<h2 id="conclusion"> Conclusion</h2>

TrinetraAI demonstrates the integration of IoT, Machine Learning, GPS tracking, and web technologies to develop an intelligent safety monitoring system for women and children.
By combining a wearable device with a Guardian Dashboard and Police Portal, the project provides a connected approach to location monitoring, distress detection, and emergency alert management.

---

<h2 id="future-scope"> Future Scope</h2>

The system can be enhanced further through:

- GSM-based communication for alerts without depending on Wi-Fi connectivity.
- Tamper detection for improved device security.
- Advanced voice and crying detection.
- Integration of real-world datasets for improved Machine Learning performance.
- Mobile application integration.
- Improved emergency response and notification mechanisms.

<h2 id="team-members-project-guide">👥 Team Members & Project Guide</h2>

## Team Members & Project Guide

### Team Members

This project was collaboratively developed by:

1. **Shreya Dewalkar**
2. **Vidhi Bansod**
3. **Sujal Bhupal**
4. **Sanika Randive**
5. **Tanshri Zade**
6. **Vaishnavi Nimje**

### Project Guide

**Dr. Jagdish Pimple**

Department of Artificial Intelligence  
GH Raisoni College of Engineering and Management, Nagpur

---

<p align="center">
  <b>TrinetraAI – Intelligent Safety System</b><br>
  <i>Technology for a Safer Tomorrow.</i>
</p>


