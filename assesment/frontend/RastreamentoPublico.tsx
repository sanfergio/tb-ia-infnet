import { FormEvent, useState } from "react";

type EstadoRastreamento = {
  codigo_rastreio: string;
  status: "PENDENTE" | "EM_TRANSITO" | "ENTREGUE" | "CANCELADA";
  janela_horas: number;
};

const STATUS_VALIDOS = [
  "PENDENTE",
  "EM_TRANSITO",
  "ENTREGUE",
  "CANCELADA",
] as const;

type RastreamentoPublicoProps = {
  apiBaseUrl?: string;
};

function respostaValida(dados: unknown): dados is EstadoRastreamento {
  if (typeof dados !== "object" || dados === null) {
    return false;
  }
  const estado = dados as Record<string, unknown>;
  return (
    typeof estado.codigo_rastreio === "string" &&
    /^[A-Z]{2}\d{9}BR$/.test(estado.codigo_rastreio) &&
    typeof estado.status === "string" &&
    STATUS_VALIDOS.includes(estado.status as (typeof STATUS_VALIDOS)[number]) &&
    typeof estado.janela_horas === "number" &&
    Number.isFinite(estado.janela_horas) &&
    estado.janela_horas > 0
  );
}

export default function RastreamentoPublico({
  apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "",
}: RastreamentoPublicoProps) {
  const [codigo, setCodigo] = useState("");
  const [entrega, setEntrega] = useState<EstadoRastreamento | null>(null);
  const [erro, setErro] = useState("");
  const [buscando, setBuscando] = useState(false);

  async function buscar(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setErro("");
    setEntrega(null);
    const normalizado = codigo.trim().toUpperCase();
    if (!/^[A-Z]{2}\d{9}BR$/.test(normalizado)) {
      setErro("Confira o código de rastreamento informado.");
      return;
    }

    setBuscando(true);
    try {
      const resposta = await fetch(
        `${apiBaseUrl}/public/rastreamento/${encodeURIComponent(normalizado)}`,
      );
      if (!resposta.ok) {
        throw new Error("Rastreamento indisponível.");
      }
      const dados: unknown = await resposta.json();
      if (!respostaValida(dados)) {
        throw new Error("Resposta inválida.");
      }
      setEntrega(dados);
    } catch {
      setErro("Não foi possível consultar a entrega. Confira o código.");
    } finally {
      setBuscando(false);
    }
  }

  return (
    <main className="mx-auto max-w-xl rounded-2xl bg-white p-6 shadow">
      <h1 className="text-2xl font-bold text-purple-950">
        Rastreie sua entrega
      </h1>
      <p className="mt-2 text-slate-600">
        Consulte o status usando o código de rastreamento.
      </p>
      <form className="mt-6 flex flex-col gap-3 sm:flex-row" onSubmit={buscar}>
        <label className="sr-only" htmlFor="codigo-rastreamento">
          Código de rastreamento
        </label>
        <input
          autoComplete="off"
          className="min-w-0 flex-1 rounded-lg border border-slate-300 px-3 py-2 uppercase"
          id="codigo-rastreamento"
          maxLength={13}
          onChange={(event) => setCodigo(event.target.value.toUpperCase())}
          placeholder="AA123456789BR"
          value={codigo}
        />
        <button
          className="rounded-lg bg-purple-800 px-5 py-2 font-semibold text-white hover:bg-purple-900 disabled:opacity-60"
          disabled={buscando}
          type="submit"
        >
          {buscando ? "Consultando..." : "Buscar"}
        </button>
      </form>
      {erro && (
        <p aria-live="polite" className="mt-4 text-sm text-red-700" role="alert">
          {erro}
        </p>
      )}
      {entrega && (
        <section
          aria-live="polite"
          className="mt-6 rounded-xl bg-purple-50 p-4"
          aria-label="Resultado do rastreamento"
        >
          <p className="font-semibold text-purple-950">
            Status: {entrega.status}
          </p>
          {(entrega.status === "ENTREGUE" ||
            entrega.status === "CANCELADA") && (
            <p className="mt-1 text-slate-700">
              {entrega.status === "ENTREGUE"
                ? "A entrega foi concluída."
                : "A entrega foi cancelada."}
            </p>
          )}
          {entrega.status !== "ENTREGUE" &&
            entrega.status !== "CANCELADA" && (
              <p className="mt-1 text-slate-700">
                Previsão: até {entrega.janela_horas} hora(s).
              </p>
            )}
        </section>
      )}
    </main>
  );
}
