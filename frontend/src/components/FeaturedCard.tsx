import Image from "next/image";

type Props = {
  image: string;
  category: string;
  title: string;
  description: string;
};

export default function FeaturedCard({
  image,
  category,
  title,
  description,
}: Props) {
  return (
    <div className="featured-card">
      <Image
        src={image}
        alt={title}
        width={700}
        height={400}
        className="featured-image"
      />

      <div className="featured-content">
        <span className="featured-category">{category}</span>

        <h2>{title}</h2>

        <p>{description}</p>
      </div>
    </div>
  );
}