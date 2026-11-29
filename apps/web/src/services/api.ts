export type BackendStatus = {version:string; database:'ready'|'unavailable'|'unknown'};
const isRecord = (value: unknown): value is Record<string, unknown> => typeof value === 'object' && value !== null;
async function json(path:string, signal:AbortSignal):Promise<{response:Response; body:unknown}> {
  const response = await fetch(path,{signal,cache:'no-store',headers:{Accept:'application/json'}});
  return {response,body:await response.json() as unknown};
}
export async function getBackendStatus(signal:AbortSignal):Promise<BackendStatus> {
  const health = await json('/health',signal);
  if (!health.response.ok || !isRecord(health.body) || health.body.status !== 'ok' || health.body.service !== 'electrohome-api') throw new Error('Backend chưa phản hồi hợp lệ.');
  const version = await json('/api/v1/version',signal);
  if (!version.response.ok || !isRecord(version.body) || typeof version.body.version !== 'string') throw new Error('Không đọc được phiên bản API.');
  let database:BackendStatus['database'] = 'unknown';
  try {
    const ready = await json('/ready',signal);
    if (ready.response.ok && isRecord(ready.body) && ready.body.status === 'ready' && isRecord(ready.body.dependencies) && ready.body.dependencies.postgresql === 'ok') database='ready';
    else if (ready.response.status === 503) database='unavailable';
  } catch (error) { if (signal.aborted) throw error; }
  return {version:version.body.version,database};
}
