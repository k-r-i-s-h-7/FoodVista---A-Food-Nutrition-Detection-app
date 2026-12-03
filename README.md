# 🍽️ Food Vista — AI-Powered Food Detection & Nutrition Estimation

<div align="center">

**Turn a food image into nutritional insights.**

An AI-powered food analysis application that uses computer vision and deep learning to identify food items, estimate portions, and derive nutritional information.

[![Frontend](https://img.shields.io/badge/Frontend-Repository-blue?logo=github)](https://github.com/k-r-i-s-h-7/Food-Vista)
[![Backend](https://img.shields.io/badge/Backend-Repository-green?logo=github)](https://github.com/k-r-i-s-h-7/FoodVista-Backend)
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Computer Vision](https://img.shields.io/badge/Computer_Vision-Deep_Learning-purple)](https://pytorch.org/)

</div>

---

## 📌 Overview

Food Vista is a food detection and nutritional analysis application designed to simplify dietary tracking through computer vision.

Instead of manually searching for food items and entering their quantities, users can upload a photograph of their meal and let the application analyse its contents.

The system focuses on the challenges of real-world food analysis, particularly multi-item meals, overlapping ingredients, varying portion sizes, and regional cuisines such as Indian food.

The goal is to transform an ordinary food photograph into structured nutritional information, including:

- Food item identification
- Food region detection and segmentation
- Portion-size estimation
- Calorie estimation
- Macronutrient breakdown (protein, carbohydrates, and fats)

## ✨ Key Features

### 🔍 Food Detection
- Detects multiple food items within a single image.
- Uses YOLO-based object detection.
- Designed to handle visually complex meals containing multiple food categories.

### 🧩 Image Segmentation
- Isolates individual food regions from the surrounding image.
- Helps distinguish different food items within a shared plate or container.
- Supports downstream portion estimation.

### ⚖️ Portion Estimation
- Explores reference-based size estimation to approximate food dimensions.
- Uses depth information to account for differences in object distance and perspective.
- Converts visual measurements into estimated food quantities.

### 🥗 Nutritional Analysis
- Maps identified food items and estimated quantities to nutritional information.
- Calculates estimated calories, protein, carbohydrates, and fats.
- Provides a structured nutritional summary for the analysed meal.

### 📱 Application Interface
- Image-based food analysis workflow.
- Frontend and backend separated into independent repositories.
- Designed for integration with web and mobile interfaces.

## 🧠 Computer Vision Pipeline

Food Vista follows a multi-stage processing approach.

```mermaid
flowchart TD
    A[Upload Food Image] --> B[Image Preprocessing]
    B --> C[Food Detection - YOLO]
    C --> D[Food Region Segmentation]
    D --> E[Depth Estimation]
    E --> F[Reference-Based Portion Estimation]
    F --> G[Estimated Food Quantity]
    G --> H[Nutritional Mapping]
    H --> I[Calories and Macronutrients]
    I --> J[Structured Nutrition Report]
```

### Pipeline Breakdown

| Stage | Description |
|---|---|
| Image Input | Accepts a photograph of a meal |
| Detection | Identifies food categories and bounding boxes |
| Segmentation | Isolates individual food regions |
| Depth Estimation | Provides relative or metric depth information depending on the model |
| Portion Estimation | Estimates food dimensions and quantities using visual references |
| Nutritional Mapping | Maps food categories and quantities to nutritional values |
| Output | Generates a nutritional summary |

## 🛠️ Technology Stack

### Computer Vision & Machine Learning

- Python
- PyTorch
- YOLO
- Image segmentation models
- MiDaS / depth estimation models
- OpenCV
- NumPy

### Backend

- FastAPI
- Python
- REST APIs
- Image processing pipelines

### Frontend

- React Native
- Expo
- TypeScript

### Data & Infrastructure

- Nutritional reference data
- Image preprocessing
- Model inference pipelines

## 🏗️ Project Architecture

The application is split into two primary components:

| Component | Repository | Responsibility |
|---|---|---|
| Frontend | [Food-Vista](https://github.com/k-r-i-s-h-7/Food-Vista) | User interface and image upload |
| Backend | [FoodVista-Backend](https://github.com/k-r-i-s-h-7/FoodVista-Backend) | Image processing, model inference and nutritional analysis |

The frontend communicates with the backend through HTTP requests. The backend processes uploaded images and returns the analysis results.

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- Git
- A compatible PyTorch environment
- Required model weights and datasets

### 1. Clone the repositories

```bash
git clone https://github.com/k-r-i-s-h-7/Food-Vista.git
git clone https://github.com/k-r-i-s-h-7/FoodVista-Backend.git
```

### 2. Set up the backend

```bash
cd FoodVista-Backend

python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the required model paths, configuration values, and environment variables before starting the server.

Start the FastAPI application using the entry point configured in the backend repository.

### 3. Set up the frontend

```bash
cd Food-Vista

npm install
```

Configure the backend API URL in the frontend environment configuration.

Start the development server using the project's configured start script.

```bash
npm start
```

> **Note:** Exact entry points, dependency files, and environment variable names should be verified against the current repository structure.

## ⚠️ Limitations

Food Vista is an estimation system, not a precision weighing instrument.

Its results can be affected by:

- Overlapping food items and segmentation errors.
- Variations in recipes, ingredients, and cooking methods.
- Differences between estimated and actual food density.

Nutritional outputs should therefore be treated as approximate values rather than medically validated measurements.

## 🔮 Future Improvements

- Improve portion estimation across different plate and container geometries.
- Expand food recognition coverage for regional cuisines.
- Improve segmentation of overlapping and mixed dishes.
- Incorporate more comprehensive nutritional datasets.
- Improve depth estimation and reference calibration.
- Add meal history, dietary tracking, and nutritional analytics.
- Optimize model inference for mobile and real-time usage.

## 🤝 Contributing

Contributions, bug reports, and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request describing the improvements.

## 📄 License

Add an appropriate open-source license before distributing or accepting contributions.

---

<div align="center">

**Food Vista — Making food analysis smarter, one image at a time.**

</div>
