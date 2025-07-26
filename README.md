# Housing Data Analysis

This project provides a dataset (`Housing.csv`) for **housing price analysis** in India, including key residential property features and corresponding prices. The data can be used for exploratory data analysis, statistical investigations, and predictive modeling in real estate.

---

## Dataset Overview

**File:** `Housing.csv`

- **Rows:** 545
- **Columns:** 13

| Column Name        | Description                                      | Example                |
|--------------------|--------------------------------------------------|------------------------|
| price              | Sale price (INR)                                 | 13300000               |
| area               | Plot area (sq ft)                                | 7420                   |
| bedrooms           | Number of bedrooms                               | 4                      |
| bathrooms          | Number of bathrooms                              | 2                      |
| stories            | Number of floors                                 | 3                      |
| mainroad           | Access to main road                              | yes / no               |
| guestroom          | Guestroom present                                | yes / no               |
| basement           | Basement present                                 | yes / no               |
| hotwaterheating    | Hot water heating available                      | yes / no               |
| airconditioning    | Air conditioning available                       | yes / no               |
| parking            | Number of parking spaces                         | 2                      |
| prefarea           | Preferred area                                   | yes / no               |
| furnishingstatus   | Furnishing status                                | furnished / semi-furnished / unfurnished |

---

## Use Cases

- **House Price Prediction:**  
  Build regression or machine learning models to estimate the sale price based on property features.

- **Feature Impact Analysis:**  
  Analyze which property features (like location, parking, AC, etc.) most strongly influence house prices.

- **Market Segmentation & Trends:**  
  Study patterns such as typical prices by area or stories, and visualize distributions.

- **Business Intelligence & Real Estate Insights:**  
  Inform investment, sales, and marketing strategies with data-driven evidence.

---

## Sample Output Example

_A sample of the dataset (first 5 rows):_

| price     | area | bedrooms | bathrooms | stories | mainroad | guestroom | basement | hotwaterheating | airconditioning | parking | prefarea | furnishingstatus   |
|-----------|------|----------|-----------|---------|----------|-----------|----------|-----------------|-----------------|---------|----------|--------------------|
| 13300000  | 7420 |     4    |     2     |    3    | yes      | no        | no       | no              | yes             |   2     | yes      | furnished         |
| 12250000  | 8960 |     4    |     4     |    4    | yes      | no        | no       | no              | yes             |   3     | no       | furnished         |
| 12250000  | 9960 |     3    |     2     |    2    | yes      | no        | yes      | no              | no              |   2     | yes      | semi-furnished    |
| 12215000  | 7500 |     4    |     2     |    2    | yes      | no        | yes      | no              | yes             |   3     | yes      | furnished         |
| 11410000  | 7420 |     4    |     1     |    2    | yes      | yes       | yes      | no              | yes             |   2     | no       | furnished         |

---

