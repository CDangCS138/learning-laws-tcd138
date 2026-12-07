import type { IncomingMessage, ServerResponse } from 'node:http';

export function progressPaths(root: string): { dir: string; file: string; backups: string };
export function handleProgress(root: string, req: IncomingMessage, res: ServerResponse): void;
