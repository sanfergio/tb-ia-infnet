import { useState } from "react";

import ConfirmarEntrega from "./ConfirmarEntrega";
import PainelAdmin, { EntregaPainel } from "./PainelAdmin";
import RastreamentoPublico from "./RastreamentoPublico";

type Pagina = "rastreamento" | "confirmacao" | "admin";

const entregasExemplo: EntregaPainel[] = [
  {
    codigo_rastreio: "RC123456789BR",
    entregador: "Entregador de demonstração",
    status: "ENTREGUE",
    criada_em: new Date().toISOString(),
  },
];

export default function App() {
  const [pagina, setPagina] = useState<Pagina>("rastreamento");

  async function confirmarEntrega() {
    await new Promise((resolve) => window.setTimeout(resolve, 400));
  }

  return (
    <div className="min-h-screen bg-slate-50 px-4 py-6 sm:px-8">
      <nav
        aria-label="Navegação principal"
        className="mx-auto mb-8 flex max-w-6xl flex-wrap gap-3"
      >
        {(
          [
            ["rastreamento", "Rastreamento"],
            ["confirmacao", "Confirmar entrega"],
            ["admin", "Painel admin"],
          ] as const
        ).map(([destino, rotulo]) => (
          <button
            aria-current={pagina === destino ? "page" : undefined}
            className={`rounded-lg px-4 py-2 font-medium ${
              pagina === destino
                ? "bg-purple-800 text-white"
                : "bg-white text-purple-900"
            }`}
            key={destino}
            onClick={() => setPagina(destino)}
            type="button"
          >
            {rotulo}
          </button>
        ))}
      </nav>
      {pagina === "rastreamento" && <RastreamentoPublico />}
      {pagina === "confirmacao" && (
        <ConfirmarEntrega onConfirmar={confirmarEntrega} />
      )}
      {pagina === "admin" && (
        <PainelAdmin concluidas={1} canceladas={0} entregas={entregasExemplo} />
      )}
    </div>
  );
}
