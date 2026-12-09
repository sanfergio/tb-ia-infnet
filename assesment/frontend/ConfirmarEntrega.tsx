import { FormEvent, useState } from "react";

type DadosConfirmacao = {
  codigo: string;
  foto: File;
  observacao: string;
};

type ConfirmarEntregaProps = {
  onConfirmar: (dados: DadosConfirmacao) => Promise<void>;
};

const PADRAO_CORREIOS = /^[A-Z]{2}\d{9}BR$/;

export default function ConfirmarEntrega({
  onConfirmar,
}: ConfirmarEntregaProps) {
  const [codigo, setCodigo] = useState("");
  const [foto, setFoto] = useState<File | null>(null);
  const [observacao, setObservacao] = useState("");
  const [erro, setErro] = useState("");
  const [enviando, setEnviando] = useState(false);
  const [sucesso, setSucesso] = useState(false);

  async function enviar(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setErro("");
    setSucesso(false);
    const codigoNormalizado = codigo.trim().toUpperCase();

    if (!PADRAO_CORREIOS.test(codigoNormalizado)) {
      setErro("Informe um código de rastreamento válido dos Correios.");
      return;
    }
    if (!foto || !foto.type.startsWith("image/")) {
      setErro("Selecione uma foto de entrega em formato de imagem.");
      return;
    }
    if (observacao.length > 500) {
      setErro("A observação deve ter no máximo 500 caracteres.");
      return;
    }

    setEnviando(true);
    try {
      await onConfirmar({
        codigo: codigoNormalizado,
        foto,
        observacao: observacao.trim(),
      });
      setSucesso(true);
    } catch {
      setErro("Não foi possível confirmar a entrega. Tente novamente.");
    } finally {
      setEnviando(false);
    }
  }

  return (
    <section className="mx-auto max-w-xl rounded-2xl bg-white p-6 shadow">
      <h1 className="text-2xl font-bold text-purple-950">
        Confirmar entrega
      </h1>
      <form className="mt-6 space-y-5" onSubmit={enviar} noValidate>
        <label className="block text-sm font-medium text-slate-700">
          Código de rastreamento
          <input
            aria-describedby={erro ? "confirmacao-erro" : undefined}
            autoComplete="off"
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 uppercase"
            maxLength={13}
            onChange={(event) => setCodigo(event.target.value.toUpperCase())}
            placeholder="AA123456789BR"
            required
            value={codigo}
          />
        </label>
        <label className="block text-sm font-medium text-slate-700">
          Foto da entrega
          <input
            accept="image/*"
            className="mt-1 block w-full rounded-lg border border-slate-300 p-2"
            onChange={(event) => setFoto(event.target.files?.[0] ?? null)}
            required
            type="file"
          />
        </label>
        <label className="block text-sm font-medium text-slate-700">
          Observação
          <textarea
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2"
            maxLength={500}
            onChange={(event) => setObservacao(event.target.value)}
            rows={4}
            value={observacao}
          />
        </label>
        {erro && (
          <p
            aria-live="polite"
            className="text-sm text-red-700"
            id="confirmacao-erro"
            role="alert"
          >
            {erro}
          </p>
        )}
        {sucesso && (
          <p aria-live="polite" className="text-sm text-green-700" role="status">
            Confirmação recebida com sucesso.
          </p>
        )}
        <button
          className="w-full rounded-lg bg-purple-800 px-4 py-3 font-semibold text-white hover:bg-purple-900 disabled:cursor-not-allowed disabled:opacity-60"
          disabled={enviando}
          type="submit"
        >
          {enviando ? "Enviando..." : "Confirmar entrega"}
        </button>
      </form>
    </section>
  );
}
