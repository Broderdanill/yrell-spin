import {Component,Input,ChangeDetectionStrategy} from '@angular/core';
import {YrellSpinDesignModel} from './yrell-spin-design.model';
@Component({standalone:true,selector:'com-yrell-spin-design',changeDetection:ChangeDetectionStrategy.OnPush,template:'<section style="padding:16px;text-align:center;border:1px dashed #8ca2bc;border-radius:12px"><div style="margin:auto;width:90px;height:90px;border-radius:50%;background:conic-gradient(#ffc83d,#ff8a45,#eb527e,#a34cc0,#6563dc,#287ee2,#13b49d,#72b943,#ffc83d);border:6px solid #253951"></div><h3>Yrell Spin Wheel</h3><p>Configure record, field IDs, selection and animation in Inspector.</p></section>'})
export class YrellSpinDesignComponent {@Input() model!:YrellSpinDesignModel;}
