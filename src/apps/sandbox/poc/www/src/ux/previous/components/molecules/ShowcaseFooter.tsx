import Link from "next/link";

export function ShowcaseFooter() {
  return (
    <footer className="page-footer">
      <Link href="/" className="footer-name">
        Semantyk
      </Link>
      <span>©</span>
      <span>2026</span>
    </footer>
  );
}
