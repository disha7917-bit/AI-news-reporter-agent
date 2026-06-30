import FeaturedCard from "./FeaturedCard";
import SmallNewsCard from "./SmallNewsCard";

type Props = {
  color: string;
  title: string;
  publishTime: string;
  image: string;
};

export default function NewsSection({
  color,
  title,
  publishTime,
  image,
}: Props) {
  return (
    <section className="news-section">

      <div className="section-header">

        <div className="section-title">

          <span
            className="section-dot"
            style={{ background: color }}
          ></span>

          <h2>{title}</h2>

          <span className="published-tag">
            PUBLISHED TODAY
          </span>

        </div>

        <div className="section-time">
          {publishTime}
        </div>

      </div>

      <div className="section-grid">

        <FeaturedCard
          image={image}
          category={title}
          title={`Latest ${title} Intelligence`}
          description={`Today's most important ${title.toLowerCase()} updates from around the world.`}
        />

        <div className="side-news">

          <SmallNewsCard
            category={title}
            title="Breaking research update released."
            source="Reuters"
            time="4 min"
          />

          <SmallNewsCard
            category={title}
            title="New startup announces latest innovation."
            source="Bloomberg"
            time="8 min"
          />

          <SmallNewsCard
            category={title}
            title="Market reacts to latest announcement."
            source="TechCrunch"
            time="15 min"
          />

        </div>

      </div>

    </section>
  );
}