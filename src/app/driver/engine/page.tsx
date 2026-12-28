'use client';

import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function EnginePerformancePage() {
  const router = useRouter();
  useEffect(() => {
    router.replace('/driver/dashboard');
  }, [router]);

  return (
    <div className="min-h-screen bg-slate-50 flex items-center justify-center font-sans text-sm text-slate-500">
      Redirecting to Driver Dashboard...
    </div>
  );
}
