import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { HttpClientModule } from '@angular/common/http';

import { AppComponent } from './app.component';
import { ImageUploadComponent } from './components/image-upload/image-upload.component';
import { TrendSelectorComponent } from './components/trend-selector/trend-selector.component';
import { ResultDisplayComponent } from './components/result-display/result-display.component';

@NgModule({
  declarations: [
    AppComponent,
    ImageUploadComponent,
    TrendSelectorComponent,
    ResultDisplayComponent
  ],
  imports: [
    BrowserModule,
    HttpClientModule
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }
