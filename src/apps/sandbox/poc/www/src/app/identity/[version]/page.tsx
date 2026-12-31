// Va primero: define el orden de capas que usan los componentes.
import "@/ux/previous/styles/index.styles.css";
import { DesignSystem } from "@/ux/previous/components/pages/DesignSystem";
import { DEFAULT_VERSION, VERSIONS, type PreviousVersion } from "@/ux/lib/showcase-version";

export const metadata = { title: "Semantyk · Identidad" };

export const dynamicParams = false;

export function generateStaticParams() {
  return VERSIONS.filter(({ value }) => value !== DEFAULT_VERSION).map(({ value }) => ({ version: value }));
}

export default async function PreviousIdentityPage({ params }: { params: Promise<{ version: PreviousVersion }> }) {
  return <DesignSystem version={(await params).version} />;
}
