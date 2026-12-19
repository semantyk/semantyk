import Link from "next/link";
import "./home.css";
import { HomeMarca } from "./HomeMarca";

export default function HomePage() {
  return (
    <main className="home">
      <link rel="prefetch" href="/mgt/hiperesfera.css" as="style" />
      <link
        rel="prefetch"
        href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@3.59.0/dist/tabler-icons.min.css"
        as="style"
      />
      <div className="home-stack">
        <div className="home-header">
          <HomeMarca />
          <h1>Semantyk</h1>
        </div>
        <ul>
          <li>
            <Link href="/identity">Identidad</Link>
          </li>
          <li>
            <Link href="/mgt">MGT</Link>
          </li>
        </ul>
      </div>
    </main>
  );
}
