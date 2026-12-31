// Va primero: define el orden de capas que usan los componentes.
import "@semantyk/ux/styles/index.styles.css";
import { Login } from "@/ux/components/pages/Login";

export const metadata = { title: "Acceder · Semantyk" };

export default function LoginPage() {
  return <Login />;
}
