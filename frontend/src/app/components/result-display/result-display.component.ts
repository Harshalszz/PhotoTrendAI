import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-result-display',
  templateUrl: './result-display.component.html',
  styleUrls: ['./result-display.component.css']
})
export class ResultDisplayComponent {
  @Input() url: string | null = null;
  @Input() loading = false;
  @Input() error: string | null = null;
} 