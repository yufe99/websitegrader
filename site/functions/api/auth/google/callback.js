import { googleCallback } from "../../../_lib/auth.js";
export const onRequestGet = ({ request, env }) => googleCallback(request, env);
