import { googleStart } from "../../../_lib/auth.js";
export const onRequestGet = ({ request, env }) => googleStart(request, env);
