import { reportAccess } from "../_lib/pay.js";
export const onRequestGet = ({ request, env }) => reportAccess(request, env);
