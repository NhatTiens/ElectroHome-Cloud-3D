import {afterEach,describe,expect,it,vi} from 'vitest';
import {getBackendStatus} from './api';
const signal = new AbortController().signal;
const response = (body:unknown,status=200)=>new Response(JSON.stringify(body),{status});
afterEach(()=>vi.unstubAllGlobals());
describe('API client (test-only fetch fixtures)',()=>{
  it('reports real response fields',async()=>{
    vi.stubGlobal('fetch',vi.fn().mockResolvedValueOnce(response({status:'ok',service:'electrohome-api'})).mockResolvedValueOnce(response({version:'0.1.0'})).mockResolvedValueOnce(response({status:'ready',dependencies:{postgresql:'ok'}})));
    await expect(getBackendStatus(signal)).resolves.toEqual({version:'0.1.0',database:'ready'});
  });
  it('does not report unavailable DB ready',async()=>{
    vi.stubGlobal('fetch',vi.fn().mockResolvedValueOnce(response({status:'ok',service:'electrohome-api'})).mockResolvedValueOnce(response({version:'0.1.0'})).mockResolvedValueOnce(response({error:{}},503)));
    await expect(getBackendStatus(signal)).resolves.toEqual({version:'0.1.0',database:'unavailable'});
  });
  it('rejects invalid liveness',async()=>{vi.stubGlobal('fetch',vi.fn().mockResolvedValue(response({status:'ok'})));await expect(getBackendStatus(signal)).rejects.toThrow();});
  it('rejects network failure',async()=>{vi.stubGlobal('fetch',vi.fn().mockRejectedValue(new Error('offline')));await expect(getBackendStatus(signal)).rejects.toThrow('offline');});
});
