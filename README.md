# YouTube Trending Videos Analysis

A data project using Python, pandas, MongoDB Atlas and Plotly. I cleaned a YouTube trending dataset, stored it in a cloud database, and used MongoDB queries to explore it.

## Dataset
"Trending videos on Youtube" from Kaggle. It has 115 videos and 16 columns after cleaning (channel, category, views, likes, comments and more).

## Tools
- Python
- pandas
- MongoDB Atlas (cloud database)
- PyMongo
- Plotly
- Jupyter Notebook

## What I did
1. **Cleaned the data** in pandas: filled missing counts, converted counts to whole numbers, converted `publishedAt` to a date, and dropped an extra column.
2. **Connected to MongoDB Atlas** with PyMongo. The connection string is kept in a `.env` file so the password is not in the code.
3. **Stored the data** in a collection by turning each row into a document.
4. **Queried the data** to find the top 5 videos by views using `find`, `sort` and `limit`.
5. **Ran an aggregation pipeline** (`$group` and `$avg`) to get the average views for each video category.
6. **Checked the result** against pandas `groupby`. The numbers matched.
7. **Charted the result** with a Plotly bar chart.

## How to run it
1. Clone this repo.
2. Install the packages: `pandas`, `plotly`, `pymongo`, `python-dotenv`.
3. Make a free MongoDB Atlas cluster.
4. Make a `.env` file with `MONGODB_URI=your_connection_string`.
5. Open `analysis.ipynb` and run the cells in order.
6. Run the insert cell only once, or you will get duplicate data.

## What I learned
- How to connect to a cloud database and keep secrets out of GitHub.
- How MongoDB stores data as documents in collections.
- How an aggregation pipeline works.