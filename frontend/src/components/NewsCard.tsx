type Props = {

    title: string;

    category: string;

    time: string;

    description: string;

};

export default function NewsCard({

    title,

    category,

    time,

    description,

}: Props) {

    return (

        <div className="news-card">

            <span className="category">

                {category}

            </span>

            <h2>

                {title}

            </h2>

            <p>

                {description}

            </p>

            <small>

                Published at {time}

            </small>

        </div>

    );

}