'use client';

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRouter, useSearchParams } from 'next/navigation';
import {
  Bus,
  CheckCircle2,
  AlertTriangle,
  ArrowLeft,
  ShieldCheck,
  MapPin,
  RefreshCw,
  CloudRain,
  Wind,
  Droplets,
  Eye,
  Navigation,
  ArrowLeftRight,
} from 'lucide-react';
import { smartBusApi } from '../../../services/api';
import { RouteAnalysisResponse } from '../../../types';
import { RiskBadge } from '../../../components/safety/RiskBadge';
import { SimpleMap } from '../../../components/maps/SimpleMap';

function PassengerContent() {
  const router = useRouter();
  const searchParams = useSearchParams();

  // Search parameters or synced localStorage route with default Anantapur -> Hyderabad
  const paramSource = searchParams.get('source');
  const paramDest = searchParams.get('destination');

  const [activeSource, setActiveSource] = useState<string>('Anantapur');
  const [activeDestination, setActiveDestination] = useState<string>('Hyderabad');
  const [sourceInput, setSourceInput] = useState<string>('Anantapur');
  const [destinationInput, setDestinationInput] = useState<string>('Hyderabad');

  const [analysis, setAnalysis] = useState<RouteAnalysisResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [acceptedAlternative, setAcceptedAlternative] = useState(false);
  const [isSyncedWithDriver, setIsSyncedWithDriver] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  // Helper to load route analysis
  const loadRouteData = async (src: string, dst: string) => {
    setIsLoading(true);
    setErrorMessage(null);
    try {
      const data = await smartBusApi.analyzeRoute(src, dst);
      setAnalysis(data);
      if (data.source?.locationName) setActiveSource(data.source.locationName);
      if (data.destination?.locationName) setActiveDestination(data.destination.locationName);
    } catch (err: any) {
      console.error('[PASSENGER ERROR] Failed to load journey analysis:', err);
      setErrorMessage(`Unable to fetch route details for "${src}" ➔ "${dst}".`);
    } finally {
      setIsLoading(false);
    }
  };

  // Determine initial route on mount & setup live storage listener from Driver Dashboard
  useEffect(() => {
    let initialSrc = paramSource || 'Anantapur';
    let initialDst = paramDest || 'Hyderabad';

    if (!paramSource || !paramDest) {
      if (typeof window !== 'undefined') {
        try {
          const saved = localStorage.getItem('active_bus_route');
          if (saved) {
            const parsed = JSON.parse(saved);
            if (parsed.source && parsed.destination) {
              initialSrc = parsed.source;
              initialDst = parsed.destination;
            }
          }
        } catch (e) {
          console.warn('Failed to parse active_bus_route:', e);
        }
      }
    }

    setActiveSource(initialSrc);
    setActiveDestination(initialDst);
    setSourceInput(initialSrc);
    setDestinationInput(initialDst);
    loadRouteData(initialSrc, initialDst);

    // Live sync listener: auto-update when driver changes coordinates in dashboard
    const handleRouteChanged = (e: any) => {
      const detail = e.detail;
      if (detail?.source && detail?.destination) {
        setActiveSource(detail.source);
        setActiveDestination(detail.destination);
        setSourceInput(detail.source);
        setDestinationInput(detail.destination);
        setIsSyncedWithDriver(true);
        loadRouteData(detail.source, detail.destination);
      }
    };

    const handleStorageChange = (e: StorageEvent) => {
      if (e.key === 'active_bus_route' && e.newValue) {
        try {
          const parsed = JSON.parse(e.newValue);
          if (parsed.source && parsed.destination) {
            setActiveSource(parsed.source);
            setActiveDestination(parsed.destination);
            setSourceInput(parsed.source);
            setDestinationInput(parsed.destination);
            setIsSyncedWithDriver(true);
            loadRouteData(parsed.source, parsed.destination);
          }
        } catch (err) {
          console.warn('Storage sync error:', err);
        }
      }
    };

    window.addEventListener('active_bus_route_changed', handleRouteChanged);
    window.addEventListener('storage', handleStorageChange);

    return () => {
      window.removeEventListener('active_bus_route_changed', handleRouteChanged);
      window.removeEventListener('storage', handleStorageChange);
    };
  }, [paramSource, paramDest]);

  const handleRouteSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSyncedWithDriver(false);
    setActiveSource(sourceInput);
    setActiveDestination(destinationInput);
    loadRouteData(sourceInput, destinationInput);
  };

  const handleSyncWithDriver = () => {
    if (typeof window !== 'undefined') {
      try {
        const saved = localStorage.getItem('active_bus_route');
        if (saved) {
          const parsed = JSON.parse(saved);
          if (parsed.source && parsed.destination) {
            setSourceInput(parsed.source);
            setDestinationInput(parsed.destination);
            setActiveSource(parsed.source);
            setActiveDestination(parsed.destination);
            setIsSyncedWithDriver(true);
            loadRouteData(parsed.source, parsed.destination);
            return;
          }
        }
      } catch (e) {
        console.warn(e);
      }
    }
    // Fallback default
    setSourceInput('Anantapur');
    setDestinationInput('Hyderabad');
    setActiveSource('Anantapur');
    setActiveDestination('Hyderabad');
    setIsSyncedWithDriver(true);
    loadRouteData('Anantapur', 'Hyderabad');
  };

  const stopSafety = analysis?.stopSafety;
  const isSafe = stopSafety?.riskLevel === 'LOW';
  const hasCandidates = stopSafety?.candidates && stopSafety.candidates.length > 0;
  const recommendedStop = hasCandidates ? stopSafety.candidates[0] : null;

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans pb-16">
      {/* Top Header */}
      <header className="sticky top-0 z-30 bg-white border-b border-slate-200 shadow-xs">
        <div className="max-w-4xl mx-auto px-4 h-16 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2">
            <div className="flex items-center justify-center w-9 h-9 rounded-lg bg-blue-600 text-white">
              <Bus className="w-5 h-5" />
            </div>
            <div>
              <span className="font-black text-slate-900 text-base block leading-none">SMART BUS</span>
              <span className="text-[10px] text-slate-400 font-bold">Passenger Live Portal</span>
            </div>
          </Link>

          <div className="flex items-center gap-2">
            <button
              onClick={handleSyncWithDriver}
              className={`text-xs font-extrabold px-3 py-1 rounded-full border flex items-center gap-1.5 transition-all ${
                isSyncedWithDriver
                  ? 'bg-emerald-50 border-emerald-200 text-emerald-700'
                  : 'bg-amber-50 border-amber-200 text-amber-800 hover:bg-amber-100'
              }`}
              title="Click to sync with Driver's selected active route"
            >
              <span
                className={`w-2 h-2 rounded-full animate-pulse ${
                  isSyncedWithDriver ? 'bg-emerald-500' : 'bg-amber-500'
                }`}
              />
              <span>{isSyncedWithDriver ? 'Synced with Driver Route' : 'Sync Driver Route'}</span>
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 py-6 space-y-6">
        {/* Navigation Bar */}
        <div className="flex items-center justify-between flex-wrap gap-2">
          <button
            onClick={() => router.push('/')}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white border border-slate-200 text-xs font-bold text-slate-700 hover:bg-slate-100 transition-colors shadow-xs"
          >
            <ArrowLeft className="w-4 h-4 text-slate-500" />
            <span>Back to Home</span>
          </button>

          <span className="text-xs text-slate-500 font-bold bg-white px-3 py-1 rounded-lg border border-slate-200">
            Bus Fleet ID: <strong className="text-blue-600">{analysis?.journeyTelemetry?.busId || 'AP-TS TRANSIT'}</strong>
          </span>
        </div>

        {/* Page Title & Active Corridor Banner */}
        <div className="p-5 bg-gradient-to-r from-blue-900 to-indigo-900 text-white rounded-2xl shadow-md space-y-3">
          <div className="flex items-center justify-between flex-wrap gap-2">
            <div>
              <span className="text-[10px] font-extrabold uppercase tracking-widest text-blue-300 block">
                Passenger Live Corridor View
              </span>
              <h1 className="text-2xl font-black tracking-tight mt-0.5">
                {activeSource} &rarr; {analysis?.upcomingLocation?.locationName || 'En Route'} &rarr; {activeDestination}
              </h1>
            </div>
            <div className="px-3 py-1 rounded-full bg-white/10 backdrop-blur-md text-xs font-bold border border-white/20">
              {analysis?.route?.distanceKm ? `${analysis.route.distanceKm} km total` : 'Live Telemetry'}
            </div>
          </div>

          <p className="text-xs text-blue-100 font-medium leading-relaxed">
            Real-time passenger portal displaying live weather conditions, en route corridor cities, vector map navigation, and stop safety intelligence for <strong>{activeSource}</strong> to <strong>{activeDestination}</strong>.
          </p>
        </div>

        {/* City Route Selection Form / Quick Select */}
        <section className="p-4 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-3">
          <div className="flex items-center justify-between border-b border-slate-100 pb-2">
            <span className="text-xs font-bold text-slate-600 uppercase tracking-wider flex items-center gap-1.5">
              <MapPin className="w-4 h-4 text-blue-600" />
              <span>Selected City Corridor Details</span>
            </span>
            {!isSyncedWithDriver && (
              <button
                type="button"
                onClick={handleSyncWithDriver}
                className="text-[11px] font-bold text-blue-600 hover:underline flex items-center gap-1"
              >
                <RefreshCw className="w-3 h-3" />
                Reset to Driver Selection
              </button>
            )}
          </div>

          <form onSubmit={handleRouteSubmit} className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5">
            <div className="flex-1 relative">
              <span className="absolute left-3 top-2.5 text-[10px] font-bold text-slate-400 uppercase">Boarding City</span>
              <input
                type="text"
                list="passenger-places"
                value={sourceInput}
                onChange={(e) => setSourceInput(e.target.value)}
                placeholder="Origin City (e.g. Anantapur)"
                className="w-full pt-6 pb-2 px-3 rounded-xl border border-slate-200 bg-slate-50/50 text-xs font-extrabold text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white"
              />
            </div>

            <button
              type="button"
              onClick={() => {
                const s = destinationInput;
                const d = sourceInput;
                setSourceInput(s);
                setDestinationInput(d);
                setActiveSource(s);
                setActiveDestination(d);
                loadRouteData(s, d);
              }}
              title="Swap cities"
              className="p-3 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors flex items-center justify-center self-center sm:self-stretch"
            >
              <ArrowLeftRight className="w-4 h-4" />
            </button>

            <div className="flex-1 relative">
              <span className="absolute left-3 top-2.5 text-[10px] font-bold text-slate-400 uppercase">Destination City</span>
              <input
                type="text"
                list="passenger-places"
                value={destinationInput}
                onChange={(e) => setDestinationInput(e.target.value)}
                placeholder="Destination City (e.g. Hyderabad)"
                className="w-full pt-6 pb-2 px-3 rounded-xl border border-slate-200 bg-slate-50/50 text-xs font-extrabold text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white"
              />
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="px-5 py-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-black text-xs transition-colors flex items-center justify-center gap-2 shadow-sm disabled:opacity-50"
            >
              <RefreshCw className={`w-4 h-4 ${isLoading ? 'animate-spin' : ''}`} />
              <span>{isLoading ? 'Loading...' : 'View City Data'}</span>
            </button>
          </form>

          {/* Quick Select Presets */}
          <div className="flex flex-wrap items-center gap-1.5 pt-1">
            <span className="text-[10px] font-bold text-slate-400 uppercase mr-1">Quick Corridor Presets:</span>
            {[
              { src: 'Anantapur', dst: 'Hyderabad', label: 'Anantapur ➔ Hyderabad' },
              { src: 'Vijayawada', dst: 'Visakhapatnam', label: 'Vijayawada ➔ Vizag' },
              { src: 'Anantapur', dst: 'Tirupati', label: 'Anantapur ➔ Tirupati' },
              { src: 'Chennai', dst: 'Coimbatore', label: 'Chennai ➔ Coimbatore' },
              { src: 'Hyderabad', dst: 'Warangal', label: 'Hyderabad ➔ Warangal' },
            ].map((preset, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => {
                  setSourceInput(preset.src);
                  setDestinationInput(preset.dst);
                  setActiveSource(preset.src);
                  setActiveDestination(preset.dst);
                  setIsSyncedWithDriver(false);
                  loadRouteData(preset.src, preset.dst);
                }}
                className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border transition-all ${
                  activeSource === preset.src && activeDestination === preset.dst
                    ? 'bg-blue-600 text-white border-blue-600'
                    : 'bg-slate-100 hover:bg-blue-50 text-slate-700 hover:text-blue-700 border-slate-200'
                }`}
              >
                {preset.label}
              </button>
            ))}
          </div>

          <datalist id="passenger-places">
            <option value="Anantapur">Anantapur (Ananthapuramu, AP)</option>
            <option value="Hyderabad">Hyderabad (Telangana)</option>
            <option value="Vijayawada">Vijayawada (NTR, AP)</option>
            <option value="Visakhapatnam">Visakhapatnam (AP)</option>
            <option value="Tirupati">Tirupati (AP)</option>
            <option value="Kurnool">Kurnool (AP)</option>
            <option value="Warangal">Warangal (TS)</option>
            <option value="Chennai">Chennai (TN)</option>
            <option value="Coimbatore">Coimbatore (TN)</option>
          </datalist>
        </section>

        {isLoading || !analysis ? (
          <div className="p-12 text-center bg-white rounded-2xl border border-slate-200 shadow-sm space-y-3">
            <RefreshCw className="w-8 h-8 text-blue-600 animate-spin mx-auto" />
            <p className="text-sm font-bold text-slate-700">Loading live city & route intelligence data...</p>
          </div>
        ) : (
          <>
            {/* Journey Information Card */}
            <section className="p-6 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-4">
              <div className="flex items-center justify-between border-b border-slate-100 pb-3">
                <h2 className="text-xs font-bold text-slate-400 uppercase tracking-wider">
                  Journey &amp; Bus Status
                </h2>
                <span className="text-xs font-extrabold text-blue-600 bg-blue-50 px-2.5 py-0.5 rounded-full border border-blue-100">
                  {analysis.journeyTelemetry?.routeStatus || 'On Schedule'}
                </span>
              </div>

              <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-xs">
                <div className="p-3 bg-slate-50 rounded-xl border border-slate-100">
                  <span className="text-slate-400 font-bold block text-[10px] uppercase">
                    Boarding City
                  </span>
                  <span className="font-black text-slate-900 text-sm mt-0.5 block">
                    {analysis.source?.locationName || activeSource}
                  </span>
                  <span className="text-[10px] text-slate-500">Origin Point</span>
                </div>

                <div className="p-3 bg-slate-50 rounded-xl border border-slate-100">
                  <span className="text-slate-400 font-bold block text-[10px] uppercase">
                    Drop-off City
                  </span>
                  <span className="font-black text-slate-900 text-sm mt-0.5 block">
                    {acceptedAlternative && recommendedStop ? recommendedStop.name : (analysis.destination?.locationName || activeDestination)}
                  </span>
                  <span className="text-[10px] text-slate-500">Destination Point</span>
                </div>

                <div className="p-3 bg-slate-50 rounded-xl border border-slate-100">
                  <span className="text-slate-400 font-bold block text-[10px] uppercase">
                    Current Bus Location
                  </span>
                  <span className="font-black text-blue-700 text-xs mt-0.5 block">
                    Approaching {analysis.upcomingLocation?.locationName || 'Upcoming Stop'}
                  </span>
                  <span className="text-[10px] text-slate-500">
                    {analysis.upcomingLocation?.distanceKm ? `${analysis.upcomingLocation.distanceKm} km away` : 'En route'}
                  </span>
                </div>

                <div className="p-3 bg-slate-50 rounded-xl border border-slate-100">
                  <span className="text-slate-400 font-bold block text-[10px] uppercase">
                    Estimated Arrival
                  </span>
                  <span className="font-black text-slate-900 text-sm mt-0.5 block">
                    {analysis.journeyTelemetry?.estimatedArrival || 'On Schedule'}
                  </span>
                  <span className="text-[10px] text-slate-500">
                    {analysis.route?.durationMinutes ? `${Math.round(analysis.route.durationMinutes / 60)}h ${Math.round(analysis.route.durationMinutes % 60)}m travel time` : 'Live calculated'}
                  </span>
                </div>
              </div>
            </section>

            {/* City Weather Atmospheric Details Cards */}
            <section className="space-y-3">
              <h2 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center justify-between">
                <span>Selected Cities Live Weather Details</span>
                <span className="px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-extrabold">
                  OpenWeather Live Sync
                </span>
              </h2>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {/* Origin City Card */}
                <div className="p-5 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-[10px] font-extrabold text-blue-600 uppercase tracking-wider">
                      Origin City Weather
                    </span>
                    <span className="text-[10px] text-slate-400 font-mono">
                      {analysis.source?.forecastTime || 'Live'}
                    </span>
                  </div>

                  <div>
                    <h3 className="text-xl font-black text-slate-900">
                      {analysis.source?.locationName || activeSource}
                    </h3>
                    {analysis.source?.areaDetails && (
                      <p className="text-[11px] font-semibold text-blue-600 mt-0.5">
                        {analysis.source.areaDetails}
                      </p>
                    )}
                    <div className="flex items-baseline gap-2 mt-2">
                      <span className="text-3xl font-black text-slate-900">
                        {analysis.source?.temperatureC !== undefined ? `${analysis.source.temperatureC}°C` : '--'}
                      </span>
                      <span className="text-xs font-bold text-slate-700">
                        {analysis.source?.condition || 'Clear Sky'}
                      </span>
                    </div>
                    {analysis.source?.apparentTemperatureC !== undefined && (
                      <div className="text-[11px] text-slate-500 font-medium">
                        Feels like {analysis.source.apparentTemperatureC}°C
                      </div>
                    )}
                  </div>

                  <div className="grid grid-cols-2 gap-2 text-xs pt-2 border-t border-slate-100">
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <CloudRain className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Rain: <strong>{analysis.source?.rainfallMmPerHour ?? 0} mm/h</strong></span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Wind className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>
                        Wind:{' '}
                        <strong>
                          {analysis.source?.windSpeedKmH !== undefined
                            ? `${(analysis.source.windSpeedKmH / 3.6).toFixed(1)} m/s`
                            : '0 m/s'}
                        </strong>
                      </span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Droplets className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Humidity: <strong>{analysis.source?.humidityPct ?? 0}%</strong></span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Eye className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Vis: <strong>{analysis.source?.visibilityKm ?? 10} km</strong></span>
                    </div>
                  </div>
                </div>

                {/* Destination City Card */}
                <div className="p-5 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-[10px] font-extrabold text-blue-600 uppercase tracking-wider">
                      Destination City Weather
                    </span>
                    <span className="text-[10px] text-slate-400 font-mono">
                      {analysis.destination?.forecastTime || 'Live'}
                    </span>
                  </div>

                  <div>
                    <h3 className="text-xl font-black text-slate-900">
                      {analysis.destination?.locationName || activeDestination}
                    </h3>
                    {analysis.destination?.areaDetails && (
                      <p className="text-[11px] font-semibold text-blue-600 mt-0.5">
                        {analysis.destination.areaDetails}
                      </p>
                    )}
                    <div className="flex items-baseline gap-2 mt-2">
                      <span className="text-3xl font-black text-slate-900">
                        {analysis.destination?.temperatureC !== undefined ? `${analysis.destination.temperatureC}°C` : '--'}
                      </span>
                      <span className="text-xs font-bold text-slate-700">
                        {analysis.destination?.condition || 'Clear Sky'}
                      </span>
                    </div>
                    {analysis.destination?.apparentTemperatureC !== undefined && (
                      <div className="text-[11px] text-slate-500 font-medium">
                        Feels like {analysis.destination.apparentTemperatureC}°C
                      </div>
                    )}
                  </div>

                  <div className="grid grid-cols-2 gap-2 text-xs pt-2 border-t border-slate-100">
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <CloudRain className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Rain: <strong>{analysis.destination?.rainfallMmPerHour ?? 0} mm/h</strong></span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Wind className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>
                        Wind:{' '}
                        <strong>
                          {analysis.destination?.windSpeedKmH !== undefined
                            ? `${(analysis.destination.windSpeedKmH / 3.6).toFixed(1)} m/s`
                            : '0 m/s'}
                        </strong>
                      </span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Droplets className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Humidity: <strong>{analysis.destination?.humidityPct ?? 0}%</strong></span>
                    </div>
                    <div className="flex items-center gap-1.5 text-slate-600">
                      <Eye className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                      <span>Vis: <strong>{analysis.destination?.visibilityKm ?? 10} km</strong></span>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            {/* Intermediate Corridor Cities & Stops */}
            {analysis.weatherSamples && analysis.weatherSamples.length > 2 && (
              <section className="space-y-3">
                <div className="flex items-center justify-between flex-wrap gap-2">
                  <h2 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center gap-2">
                    <Navigation className="w-3.5 h-3.5 text-blue-500" />
                    <span>En Route Intermediate Corridor Cities</span>
                    <span className="px-2 py-0.5 rounded-full bg-blue-100 text-blue-800 text-[10px] font-extrabold">
                      {analysis.weatherSamples.slice(1, -1).length} Cities Monitored
                    </span>
                  </h2>
                  <span className="text-[11px] text-slate-500 font-semibold">
                    Between {analysis.source?.locationName} &amp; {analysis.destination?.locationName}
                  </span>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  {analysis.weatherSamples.slice(1, -1).map((sample, idx) => (
                    <div
                      key={idx}
                      className="p-4 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-2 hover:border-blue-300 transition-colors"
                    >
                      <div className="flex items-center justify-between">
                        <span className="inline-flex items-center gap-1 text-[10px] font-extrabold text-blue-600 uppercase tracking-wider">
                          <MapPin className="w-3 h-3" /> Stop {idx + 1} Highway City
                        </span>
                        {sample.distanceKm !== undefined && sample.distanceKm > 0 && (
                          <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 text-[10px] font-bold">
                            {sample.distanceKm} km • ~{sample.etaMinutes ?? Math.round(sample.distanceKm * 0.9)} mins
                          </span>
                        )}
                      </div>

                      <div>
                        <h3 className="text-base font-black text-slate-900">
                          {sample.locationName}
                        </h3>
                        {sample.areaDetails && (
                          <p className="text-[11px] font-semibold text-blue-600">
                            {sample.areaDetails}
                          </p>
                        )}
                        <div className="flex items-baseline gap-2 mt-1">
                          <span className="text-2xl font-black text-slate-900">
                            {sample.temperatureC !== undefined ? `${sample.temperatureC}°C` : '--'}
                          </span>
                          <span className="text-xs font-bold text-slate-700">
                            {sample.condition || 'Clear Sky'}
                          </span>
                        </div>
                      </div>

                      <div className="grid grid-cols-2 gap-2 text-xs pt-2 border-t border-slate-100">
                        <div className="flex items-center gap-1.5 text-slate-600 text-[11px]">
                          <CloudRain className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                          <span>Rain: <strong>{sample.rainfallMmPerHour ?? 0} mm/h</strong></span>
                        </div>
                        <div className="flex items-center gap-1.5 text-slate-600 text-[11px]">
                          <Wind className="w-3.5 h-3.5 text-blue-500 shrink-0" />
                          <span>
                            Wind:{' '}
                            <strong>
                              {sample.windSpeedKmH !== undefined
                                ? `${(sample.windSpeedKmH / 3.6).toFixed(1)} m/s`
                                : '0 m/s'}
                            </strong>
                          </span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </section>
            )}

            {/* Live Route Vector Map */}
            <section className="space-y-2">
              <h2 className="text-xs font-bold text-slate-400 uppercase tracking-wider">
                Live Route Vector Map ({activeSource} ➔ {activeDestination})
              </h2>
              <SimpleMap
                sourceName={analysis.source?.locationName || activeSource}
                destinationName={analysis.destination?.locationName || activeDestination}
                upcomingName={analysis.upcomingLocation?.locationName || 'Upcoming Point'}
                routeCoordinates={analysis.route?.routeCoordinates || null}
                riskLevel={analysis.riskAssessment?.level || 'LOW'}
                currentSpeedKmH={analysis.journeyTelemetry?.currentSpeedKmH || 55}
                lastUpdate={analysis.journeyTelemetry?.lastUpdate || 'Live GPS Sync'}
                routeStatus={analysis.journeyTelemetry?.routeStatus || 'On Schedule'}
              />
            </section>

            {/* Drop-off Point Safety Card */}
            <section className="p-6 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-4">
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-lg font-black text-slate-900">Destination Drop-off Point Safety</h2>
                  <p className="text-xs text-slate-500">Live safety assessment at {acceptedAlternative && recommendedStop ? recommendedStop.name : stopSafety.stopName}</p>
                </div>
                <RiskBadge
                  level={acceptedAlternative ? 'LOW' : (stopSafety.riskLevel as any)}
                  size="sm"
                />
              </div>

              <div className="space-y-2 text-xs">
                <div className="flex justify-between py-1.5 border-b border-slate-100">
                  <span className="text-slate-500">Selected Drop Point:</span>
                  <span className="font-bold text-slate-900">
                    {acceptedAlternative && recommendedStop ? recommendedStop.name : stopSafety.stopName}
                  </span>
                </div>
                <div className="flex justify-between py-1.5 border-b border-slate-100">
                  <span className="text-slate-500">Live Weather at Destination:</span>
                  <span className="font-bold text-slate-900">
                    {analysis.destination?.condition || 'Clear Sky'} ({analysis.destination?.temperatureC ?? 26}°C)
                  </span>
                </div>
                <div className="flex justify-between py-1.5 border-b border-slate-100">
                  <span className="text-slate-500">Precipitation &amp; Wind Speed:</span>
                  <span className="font-bold text-slate-900">
                    {analysis.destination?.rainfallMmPerHour ?? 0} mm/h • {analysis.destination?.windSpeedKmH ?? 0} km/h
                  </span>
                </div>
                <div className="flex justify-between py-1.5">
                  <span className="text-slate-500">Platform Safety Status:</span>
                  <span
                    className={`font-extrabold ${
                      acceptedAlternative || isSafe ? 'text-emerald-700' : 'text-amber-600'
                    }`}
                  >
                    {acceptedAlternative || isSafe ? 'Safe Platform Access Verified' : 'Weather Caution Advised'}
                  </span>
                </div>
              </div>
            </section>

            {/* Recommended Alternative Stop Card */}
            {!isSafe && hasCandidates && !acceptedAlternative && recommendedStop && (
              <section className="p-6 bg-amber-50 rounded-2xl border border-amber-200 shadow-sm space-y-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-sm font-extrabold text-amber-900 flex items-center gap-1.5">
                    <AlertTriangle className="w-4 h-4 text-amber-600" />
                    Recommended Alternative Drop-off Stop
                  </h2>
                  <RiskBadge level={recommendedStop.riskLevel as any} size="sm" />
                </div>

                <div className="space-y-2 text-xs">
                  <div className="flex justify-between py-1 border-b border-amber-100">
                    <span className="text-amber-800">Alternative Stop Name:</span>
                    <span className="font-bold text-slate-900">
                      {recommendedStop.name}
                    </span>
                  </div>
                  <div className="flex justify-between py-1 border-b border-amber-100">
                    <span className="text-amber-800">Distance from Original:</span>
                    <span className="font-bold text-slate-900">
                      {recommendedStop.distanceKm} km
                    </span>
                  </div>
                  <div className="flex justify-between py-1">
                    <span className="text-amber-800">Risk Level:</span>
                    <span className="font-bold text-emerald-700">
                      {recommendedStop.riskLevel} RISK (Score: {recommendedStop.score}/100)
                    </span>
                  </div>
                </div>

                <div className="p-3 rounded-xl bg-white border border-amber-200 text-xs text-amber-900">
                  <strong>Why recommended: </strong> Lower precipitation intensity and dry curb accessibility.
                </div>

                <div className="flex items-center gap-3 pt-2">
                  <button
                    onClick={() => setAcceptedAlternative(true)}
                    className="flex-1 py-3 px-4 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-extrabold text-xs transition-colors text-center"
                  >
                    Accept Alternative
                  </button>
                  <button
                    onClick={() => alert('Continuing to scheduled stop.')}
                    className="py-3 px-4 rounded-xl bg-white border border-slate-300 text-slate-700 font-bold text-xs hover:bg-slate-50 transition-colors"
                  >
                    Keep Current Stop
                  </button>
                </div>
              </section>
            )}

            {acceptedAlternative && recommendedStop && (
              <div className="p-4 rounded-2xl bg-emerald-100 text-emerald-900 font-bold text-xs flex items-center gap-2">
                <CheckCircle2 className="w-5 h-5 text-emerald-700" />
                <span>Alternative Stop Accepted: {recommendedStop.name}.</span>
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}

export default function PassengerDashboardPage() {
  return (
    <React.Suspense
      fallback={
        <div className="min-h-screen bg-slate-50 flex items-center justify-center text-slate-500 font-sans text-sm">
          Loading Passenger Portal...
        </div>
      }
    >
      <PassengerContent />
    </React.Suspense>
  );
}
