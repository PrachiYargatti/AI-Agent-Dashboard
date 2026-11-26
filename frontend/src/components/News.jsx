import useApi from "../hooks/useApi";

function News() {
  const { data, loading, error } = useApi("/news");
  const news = Array.isArray(data) ? data : [];

  return (
    <div className="card">
      <h2>📰 Tech News</h2>

      <div className="news-container">
        {loading ? (
          <p className="loading-state">Loading latest stories...</p>
        ) : error ? (
          <p className="empty-state">{error}</p>
        ) : news.length === 0 ? (
          <p className="empty-state">No news available</p>
        ) : (
          news.map((item, index) => (
            <div key={`${item.title}-${index}`} className="news-item">
              <a href={item.url} target="_blank" rel="noreferrer" className="news-link">
                {item.title}
              </a>
              {item.source ? <span>{item.source}</span> : null}
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default News;
