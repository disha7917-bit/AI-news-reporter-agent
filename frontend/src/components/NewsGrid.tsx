import NewsCard from "./NewsCard";

export default function NewsGrid() {

    return (

        <section className="news-grid">

            <NewsCard

                category="AI"

                title="Artificial Intelligence"

                description="Morning intelligence drop covering models, startups, research and policy."

                time="08:00 AM"

            />

            <NewsCard

                category="TECH"

                title="Technology"

                description="Afternoon technology briefing with software, cybersecurity and gadgets."

                time="01:00 PM"

            />

            <NewsCard

                category="HEALTH"

                title="Healthcare"

                description="Evening healthcare updates from medicine, biotech and research."

                time="07:00 PM"

            />

        </section>

    );

}