'use client';

import { useEffect, useState } from 'react';

import { api } from '@/lib/api';

interface SourceVerificationResponse {
  configured_integrations: { name: string; purpose: string; configured: boolean; url: string }[];
  sources: { id: number; name: string; dataset_name: string; url: string; publication_date: string | null; accessed_at: string; reporting_period_start: string | null; reporting_period_end: string | null; reliability_note: string | null }[];
}

export default function SourcesPage() {
  const [data, setData] = useState<SourceVerificationResponse | null>(null);

  useEffect(() => {
    api.getSources().then((result) => setData(result as SourceVerificationResponse)).catch(console.error);
  }, []);

  return (
    <div className="grid gap-6 lg:grid-cols-[0.8fr_1.2fr]">
      <section className="panel p-6">
        <p className="kicker">Integrations</p>
        <h2 className="panel-title">Configured source adapters</h2>
        <div className="mt-5 space-y-3">
          {data?.configured_integrations.map((item) => (
            <div key={item.name} className="rounded-2xl border border-gov-line p-4 text-sm">
              <div className="flex items-center justify-between gap-3">
                <span className="font-semibold text-gov-ink">{item.name}</span>
                <span className={`rounded-full px-3 py-1 text-xs ${item.configured ? 'bg-emerald-100 text-emerald-800' : 'bg-amber-100 text-amber-800'}`}>
                  {item.configured ? 'configured' : 'placeholder'}
                </span>
              </div>
              <p className="mt-2 text-gov-slate">{item.purpose}</p>
              <a className="mt-2 block text-gov-accent underline" href={item.url} target="_blank" rel="noreferrer">{item.url}</a>
            </div>
          ))}
        </div>
      </section>

      <section className="panel p-6">
        <p className="kicker">Verification</p>
        <h2 className="panel-title">Source reference register</h2>
        <div className="mt-5 overflow-hidden rounded-2xl border border-gov-line">
          <table className="min-w-full text-sm">
            <thead className="bg-slate-50 text-left text-gov-slate">
              <tr>
                <th className="px-4 py-3">Source</th>
                <th className="px-4 py-3">Dataset</th>
                <th className="px-4 py-3">Period</th>
                <th className="px-4 py-3">Accessed</th>
              </tr>
            </thead>
            <tbody>
              {data?.sources.map((source) => (
                <tr key={source.id} className="border-t border-gov-line align-top">
                  <td className="px-4 py-3"><a className="text-gov-accent underline" href={source.url} target="_blank" rel="noreferrer">{source.name}</a></td>
                  <td className="px-4 py-3">{source.dataset_name}</td>
                  <td className="px-4 py-3">{source.reporting_period_start} → {source.reporting_period_end}</td>
                  <td className="px-4 py-3">{source.accessed_at}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
