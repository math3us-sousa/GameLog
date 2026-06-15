import { ComponentFixture, TestBed } from '@angular/core/testing';
import { JogoFormPage } from './jogo-form.page';

describe('JogoFormPage', () => {
  let component: JogoFormPage;
  let fixture: ComponentFixture<JogoFormPage>;

  beforeEach(() => {
    fixture = TestBed.createComponent(JogoFormPage);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
