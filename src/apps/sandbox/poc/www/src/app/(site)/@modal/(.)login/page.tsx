import { Login } from "@/ux/components/pages/Login";
import { PiecesOverlay } from "@/ux/components/templates/PiecesOverlay";

export { metadata } from "@/app/login/page";

/** Desde una página del sitio, el acceso se abre encima de ella. */
export default function LoginModal() {
  return <PiecesOverlay aria-label="Acceder"><Login /></PiecesOverlay>;
}
