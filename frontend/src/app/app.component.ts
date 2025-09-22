import { Component } from '@angular/core';
import { ApiService } from './services/api.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent {
  title = 'AI Photo Studio';

  selectedFile: File | null = null;
  selectedTrend = 'Modern Lehenga';

  loading = false;
  resultUrl: string | null = null;
  error: string | null = null;

  constructor(private api: ApiService) {}

  onFileSelected(file: File) {
    this.selectedFile = file;
  }

  onTrendChange(trend: string) {
    this.selectedTrend = trend;
  }

  generate() {
    if (!this.selectedFile) {
      this.error = 'Please upload an image first.';
      return;
    }
    this.loading = true;
    this.error = null;
    this.resultUrl = null;
    this.api.generate(this.selectedFile, this.selectedTrend).subscribe({
      next: (url) => {
        this.resultUrl = url;
        this.loading = false;
      },
      error: (err: Error) => {
        this.error = err.message || 'Failed to generate image.';
        this.loading = false;
      },
    });
  }
}
