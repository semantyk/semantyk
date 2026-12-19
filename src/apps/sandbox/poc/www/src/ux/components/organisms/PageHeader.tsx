import { InicioLink } from "@/ux/components/atoms/InicioLink";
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
      <div className="page-header-start">
        <InicioLink />
        <h1>{title}</h1>
      </div>
      <HeaderTools {...tools} />
    </header>
  );
}
