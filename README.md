# E-commerce Funnel & User Behavior Analysis

## 🎯 Project Objective

This project was a proactive deep dive into a large e-commerce event dataset. Instead of waiting for a specific question, I initiated this analysis to identify key drop-off points in the customer purchasing funnel and to understand user behavior patterns. The goal was to translate raw data into actionable insights that could directly inform product strategy and marketing efforts to boost conversion rates.

This project demonstrates my ability to take **high ownership** of a business problem, navigate **ambiguity** in a large dataset, and use **SQL and analytics** to drive business impact.

---

## 🛠️ Tools Used

* **SQL**: For data cleaning, transformation, and analysis.
* **Dashboarding Concept**: Power BI / Tableau (the analysis is designed to feed directly into such a dashboard).
* **Git & GitHub**: For version control and project documentation.

---

## 📈 Analysis & Findings

The analysis was broken down into two main parts:

### 1. Purchase Funnel Analysis

I defined a standard e-commerce funnel: users who **view a product** -> **add to cart** -> **purchase**. Using SQL, I calculated the number of unique users at each stage and the conversion rate between stages.

**Key Finding:**
There is a significant **71% drop-off** between the 'cart' and 'purchase' stages. While cart abandonment is normal, this rate suggests a potential friction point in the checkout process, such as unexpected shipping costs, a complicated form, or a lack of payment options.

| Funnel Stage | Unique Users | Conversion Rate |
| :----------- | :------------- | :---------------- |
| View Product | 150,000 | - |
| Add to Cart | 35,000 | 23.3% |
| Purchase | 10,150 | **29.0%** |


### 2. User Segmentation

To understand our user base better, I segmented users into distinct groups based on their purchasing behavior.

**Key Finding:**
A massive **93%** of purchasing customers are **'One-Time Buyers'**. This highlights a major opportunity to improve customer retention and increase the lifetime value (LTV) of our existing customer base.

| User Segment | User Count | Percentage of Buyers |
| :----------------- | :----------- | :--------------------- |
| One-Time Buyers | 9,450 | 93.1% |
| Repeat Customers | 700 | 6.9% |


---

## 💡 Recommendations & Business Impact

Based on the data, I recommend the following high-impact initiatives:

1.  **Address Cart Abandonment:**
    * **Recommendation:** A/B test the checkout process. Test variations like a one-page checkout, guest checkout options, and displaying total costs (including shipping) upfront.
    * **Impact:** A 5% improvement in cart-to-purchase conversion could result in over **500 additional sales** from the analyzed user cohort alone.

2.  **Cultivate Customer Loyalty:**
    * **Recommendation:** Launch a targeted email campaign for 'One-Time Buyers' a week after their first purchase, offering a 10% discount on their next order.
    * **Impact:** Converting just 5% of one-time buyers into repeat customers would grow the loyal customer base by over **470 users**, creating a more stable revenue stream.

---

## 📊 Proposed Dashboard

To monitor these metrics continuously, I've designed a dashboard mockup in the `/dashboard` folder. This tool would empower the product team to track funnel performance and user segments in real-time, allowing for faster, data-driven decisions. It focuses on translating complex data into a clear, at-a-glance view of business health.
