import Link from "next/link";

export default function HomePage() {
  return (
    <main>
      <h1>Semantyk</h1>
      <p>
        <Link href="/identity">Identidad</Link>
      </p>
    </main>
  );
}
