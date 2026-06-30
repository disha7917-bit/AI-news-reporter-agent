type SmallNewsCardProps = {
  category: string;
  title: string;
  source: string;
  time: string;
};

export default function SmallNewsCard({
  category,
  title,
  source,
  time,
}: SmallNewsCardProps) {
  return (
    <div className="small-news-card">
      <span className="small-category">{category}</span>

      <h4>{title}</h4>

      <div className="small-footer">
        <span>{source}</span>
        <span>•</span>
        <span>{time}</span>
      </div>
    </div>
  );
}