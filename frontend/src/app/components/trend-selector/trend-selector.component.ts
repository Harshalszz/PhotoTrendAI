import { Component, EventEmitter, Output } from '@angular/core';

@Component({
  selector: 'app-trend-selector',
  templateUrl: './trend-selector.component.html',
  styleUrls: ['./trend-selector.component.css']
})
export class TrendSelectorComponent {
  @Output() trendChange = new EventEmitter<string>();

  trends: string[] = ['90s Saree', 'Gemini Trend', 'Modern Lehenga'];
  selected = this.trends[2];

  onChange(value: string): void {
    this.selected = value;
    this.trendChange.emit(this.selected);
  }
} 