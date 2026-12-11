Iris Flower Prediction Web Application

1. Project Overview

This project is an interactive Machine Learning web application developed using Python and Streamlit.

It predicts the category of an Iris flower based on four user-provided measurements.

2. Project Objective

The main objective is to deploy a trained Machine Learning model into an interactive web application that provides real-time predictions.

3. Technologies Used

- Python
- Streamlit
- Scikit-learn
- NumPy
- Joblib
- Machine Learning

4. Dataset

The project uses the built-in Iris dataset from Scikit-learn.

The dataset contains three flower categories:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

5. Input Features

The application accepts four measurements:

1. Sepal Length (cm)
2. Sepal Width (cm)
3. Petal Length (cm)
4. Petal Width (cm)

6. Machine Learning Model

A Decision Tree Classifier is trained using the Iris dataset.

The trained model is saved as "iris_model.pkl" and loaded into the Streamlit application.

7. Application Features

- Interactive measurement sliders.
- Real-time flower prediction.
- Simple and user-friendly interface.
- Prediction results displayed on the web page.

8. Project Structure

Iris-Flower-Prediction-App/
│
├── app.py
├── iris_model.pkl
├── requirements.txt
└── README.md

9. Installation

Install the required libraries:

pip install -r requirements.txt

10. How to Run

Execute the following command:

python -m streamlit run app.py

The application will open in your web browser.

11. Expected Output

The application predicts one of the following:

- Setosa
- Versicolor
- Virginica

12. Conclusion

Successfully developed an interactive Machine Learning web application using Python and Streamlit.

This project provided practical experience in model deployment, Python programming, and building interactive applications.
