export type EntregaPainel = {
  codigo_rastreio: string;
  entregador: string | null;
  status: string;
  criada_em: string;
};

type PainelAdminProps = {
  concluidas: number;
  canceladas: number;
  entregas: EntregaPainel[];
};

export default function PainelAdmin({
  concluidas,
  canceladas,
  entregas,
}: PainelAdminProps) {
  return (
    <main className="mx-auto max-w-6xl space-y-6">
      <h1 className="text-3xl font-bold text-purple-950">
        Painel administrativo
      </h1>
      <section
        aria-label="Resumo das entregas"
        className="grid gap-4 sm:grid-cols-2"
      >
        <article className="rounded-2xl bg-purple-800 p-6 text-white shadow">
          <p className="text-sm text-purple-100">Concluídas</p>
          <p className="mt-2 text-4xl font-bold">{concluidas}</p>
        </article>
        <article className="rounded-2xl bg-purple-100 p-6 text-purple-950 shadow">
          <p className="text-sm">Canceladas</p>
          <p className="mt-2 text-4xl font-bold">{canceladas}</p>
        </article>
      </section>
      <section className="overflow-hidden rounded-2xl bg-white shadow">
        <h2 className="px-5 py-4 text-lg font-semibold text-purple-950">
          Entregas por entregador
        </h2>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-slate-200 text-left">
            <thead className="bg-purple-50 text-sm text-purple-950">
              <tr>
                <th className="px-5 py-3 font-semibold">Código</th>
                <th className="px-5 py-3 font-semibold">Entregador</th>
                <th className="px-5 py-3 font-semibold">Status</th>
                <th className="px-5 py-3 font-semibold">Criada em</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {entregas.map((entrega) => (
                <tr key={entrega.codigo_rastreio}>
                  <td className="whitespace-nowrap px-5 py-3">
                    {entrega.codigo_rastreio}
                  </td>
                  <td className="px-5 py-3">
                    {entrega.entregador ?? "Não atribuído"}
                  </td>
                  <td className="px-5 py-3">{entrega.status}</td>
                  <td className="whitespace-nowrap px-5 py-3">
                    {new Date(entrega.criada_em).toLocaleString("pt-BR")}
                  </td>
                </tr>
              ))}
              {entregas.length === 0 && (
                <tr>
                  <td className="px-5 py-6 text-slate-500" colSpan={4}>
                    Nenhuma entrega para exibir.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}
