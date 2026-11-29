import {useEffect,useState} from 'react';
import {getBackendStatus,type BackendStatus} from '../../services/api';
type Status = {kind:'loading'} | {kind:'success'; data:BackendStatus} | {kind:'error';message:string};
export function useBackendStatus(attempt:number):Status {
  const [status,setStatus] = useState<Status>({kind:'loading'});
  useEffect(()=>{
    const controller = new AbortController();
    let active=true;
    const timer=window.setTimeout(()=>controller.abort(),10000);
    setStatus({kind:'loading'});
    getBackendStatus(controller.signal).then(data=>{if(active)setStatus({kind:'success',data});}).catch(()=>{if(active)setStatus({kind:'error',message:'Không xác minh được kết nối API. Vui lòng thử lại.'});}).finally(()=>window.clearTimeout(timer));
    return ()=>{active=false;controller.abort();window.clearTimeout(timer);};
  },[attempt]);
  return status;
}
