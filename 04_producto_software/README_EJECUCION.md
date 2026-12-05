# Producto Software — Sistema Web Omnicanal I&O (IHC · Grupo 3 · NRC 23788)

**Autores:** Olver Daniel Andrade Chirinos (`N00401718`) · Josué Daniel Rázuri Paredes (`N00421512`)  
**Docente:** Mg. Hugo Alejandro Mamanchura Lima · UPN 2026-2  
**Despliegue en vivo:** https://i-o-e-comerce.vercel.app/

## Contenido del Producto
- `frontend/`: Aplicación web omnicanal (**Vite + TypeScript + HTML5 Semántico + CSS3 + Bootstrap 5.3**, sistema visual *Espresso & Piedra*, **8 vistas HTML** y modo accesibilidad **WCAG 2.1 AA / Daltonismo** en el escaparate público `index.html`).
- `backend/`: API REST modular (**Node.js + Express + TypeScript + Zod + mssql + decimal.js**), documentación OpenAPI 3.0 (`docs_api/openapi.yaml`), matriz RBAC y catálogo de códigos RN.
- `DB/`: Esquemas SQL Server (`00_azure_sql_completo.sql`, `01_esquema_io_sqlserver.sql`, `02_extension_catalogo_taxonomia.sql`, `03_auth_cliente_password.sql`) y datos semilla (`seeds/01_datos_iniciales_io.sql`).
- `GUIA_MAQUETACION_FIGMA_IO.html`: Guía interactiva de tokens WCAG 2.1 AA (abrible directamente con doble clic en navegador).
- `DESIGN.md`: Especificación del sistema de diseño *Espresso & Piedra*.

## Ejecución Local Rápida (Frontend)
```bash
cd frontend
npm install
npm run dev
```
Abrir `http://localhost:5173/` (escaparate comprador `AN01`) o `http://localhost:5173/acceso.html` (selector de 7 perfiles demo: Administrador, Vendedor, Cajero, Almacenero, Community Manager y Cliente).

## Ejecución Local Opcional (Backend API)
```bash
cd backend
copy .env.example .env
npm install
npm run dev
```
