import { Injectable } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError, map } from 'rxjs/operators';

export interface GenerateResult {
  url: string;
}

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly baseUrl = (window as any).BACKEND_URL || 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  generate(file: File, trend: string): Observable<string> {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('trend', trend);

    return this.http.post<GenerateResult>(`${this.baseUrl}/generate`, formData).pipe(
      map((res) => res.url),
      catchError((error: HttpErrorResponse) => {
        const message = error?.error?.detail || error.message || 'Failed to generate image.';
        return throwError(() => new Error(message));
      })
    );
  }
} 