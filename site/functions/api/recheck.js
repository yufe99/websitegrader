import { recheck } from "../_lib/pay.js";
export const onRequestPost = ({ request, env }) => recheck(request, env);
