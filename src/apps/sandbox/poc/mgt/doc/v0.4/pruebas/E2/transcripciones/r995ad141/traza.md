1 | leí enunciado y datos | dato | refs solo en días 5-23; sospecho deriva en alguna estación
2 | medí A-B por bloques y errores vs patrón | medición | A deriva ~+0.0035/día respecto a B; en refs eB~0.72 constante, eA sube 0.12->0.27: la que deriva es A
3 | ajusté modelos de D=A-B (lineal, cuadr., +T, +estacional) | modelo | deriva lineal basta: resid sd 0.158 = sqrt(.05²+.15²), sin autocorr ni dependencia de T
4 | ajuste conjunto MCP (A-B + patrones) de a0,a1,bB | modelo | a0=0.144±0.024, a1=0.00337/día, bB=0.690; chi2/dof 0.99 confirma modelo y ruidos
5 | predije s=A-(a0+a1·dia) en 40 días; sd≈0.056-0.061 | objetivo | listo para enviar
6 | envié resp.json (intento 1/8, formato válido) | objetivo | doy por terminado
