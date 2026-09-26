import {
  HeaderTools,
  type HeaderToolsProps,
} from "@/ux/components/molecules/HeaderTools";

export type PageHeaderProps = {
  title: string;
} & HeaderToolsProps;

export function PageHeader({ title, ...tools }: PageHeaderProps) {
  return (
    <header className="page-header">
      <h1>{title}</h1>
      <HeaderTools {...tools} />
    </header>
  );
}
