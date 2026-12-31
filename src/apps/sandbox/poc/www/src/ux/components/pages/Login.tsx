"use client";

import { IconArrowLeft, IconBrandApple, IconBrandGoogle } from "@tabler/icons-react";
import Link from "next/link";
import { useState, ViewTransition } from "react";
import { Button, buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { Isotipo } from "@semantyk/ux/components/atoms/Isotipo/Isotipo";
import { Separator } from "@semantyk/ux/components/atoms/Separator/Separator";
import { PiecesField } from "@/ux/components/molecules/PiecesField";
import { PiecesPage } from "@/ux/components/templates/PiecesPage";
import { useGoBack } from "@/ux/lib/use-go-back";
import "./Login.styles.css";

/** Acceso solo con correo, a partir del bloque login-05 de shadcn. Aún no está conectado. */
export function Login() {
  const goBack = useGoBack();
  const [sent, setSent] = useState(false);

  return (
    <PiecesPage navbar={false}>
      <main className="login">
        {/* Regresa a la página anterior del sitio; si se llegó directo, a Inicio. */}
        <Link
          href="/"
          className={buttonClass({ variant: "ghost", iconOnly: true, className: "login-back" })}
          aria-label="Volver"
          onClick={(event) => {
            event.preventDefault();
            goBack();
          }}
        >
          <IconArrowLeft aria-hidden />
        </Link>

        <header>
          <ViewTransition name="semantyk-marca" share="stays">
            <Link href="/" className={buttonClass({ iconOnly: true })} data-size="xl" aria-label="Inicio">
              <Isotipo />
            </Link>
          </ViewTransition>
          <h1>Accede a Semantyk</h1>
          <p>¿Aún no tienes cuenta? <a href="#" className="interactive interactive--text">Regístrate</a></p>
        </header>

        <form
          onSubmit={(event) => {
            event.preventDefault();
            setSent(true);
          }}
        >
          <PiecesField
            label="Correo"
            type="email"
            name="email"
            autoComplete="email"
            placeholder="nombre@ejemplo.com"
            required
          />
          <Button type="submit">Acceder</Button>
          {sent && <p role="alert">El acceso aún no está disponible.</p>}
        </form>

        <Separator>o continúa con</Separator>

        <div className="login-providers">
          <Button disabled><IconBrandApple aria-hidden /> Apple</Button>
          <Button disabled><IconBrandGoogle aria-hidden /> Google</Button>
        </div>
      </main>
    </PiecesPage>
  );
}
